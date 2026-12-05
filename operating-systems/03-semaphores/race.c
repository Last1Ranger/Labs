#define _DEFAULT_SOURCE
#include <errno.h>
#include <semaphore.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>

static sem_t *gates;
static int variant;
static unsigned seed;

/* Индекс контрольной точки равен индексу её выходной группы. */
static const char *outgoing[] = {"BCIJ", "DEF", "GH", "K"};

static void die(const char *message) {
    perror(message);
    _exit(1);
}

static int destination(char name) {
    if (name == 'A') return 0;
    if (name == 'B' || name == 'C') return 1;
    if (name == 'J') return variant == 1 ? 2 : 1;
    if (strchr("DEF", name)) return 2;
    if (strchr("IGH", name)) return 3;
    return -1;
}

static int run(char name) {
    unsigned state = seed + (unsigned)name * 997u;
    unsigned delay = 5 + rand_r(&state) % 90;
    dprintf(STDOUT_FILENO, "start %c  pid=%ld  parent=%ld\n", name,
            (long)getpid(), (long)getppid());
    usleep(delay * 1000);
    int gate = destination(name);
    if (gate < 0) {
        dprintf(STDOUT_FILENO, "K finished\n");
        return 0;
    }
    if (sem_trywait(&gates[gate]) < 0) {
        if (errno != EAGAIN) die("sem_trywait");
        dprintf(STDOUT_FILENO, "point %d  late %c\n", gate + 1, name);
        return 0;
    }
    /* Победитель оставляет счётчик равным нулю до конца опыта. */
    dprintf(STDOUT_FILENO, "point %d  winner %c -> %s\n", gate + 1,
            name, outgoing[gate]);
    int failed = 0;
    for (const char *p = outgoing[gate]; *p; p++) {
        pid_t child = fork();
        if (child == 0) _exit(run(*p));
        if (child < 0) {
            perror("fork");
            failed = 1;
            break;
        }
    }
    int status;
    for (;;) {
        if (wait(&status) >= 0) {
            if (!WIFEXITED(status) || WEXITSTATUS(status)) failed = 1;
        } else if (errno != EINTR) {
            if (errno != ECHILD) die("wait");
            break;
        }
    }
    return failed;
}

int main(int argc, char **argv) {
    if (argc < 2 || argc > 3 || (strcmp(argv[1], "1") && strcmp(argv[1], "2"))) {
        fprintf(stderr, "usage: %s 1|2 [seed]\n", argv[0]);
        return 2;
    }
    variant = atoi(argv[1]);
    seed = argc == 3 ? (unsigned)strtoul(argv[2], NULL, 10) : (unsigned)time(NULL);
    gates = mmap(NULL, 4 * sizeof(*gates), PROT_READ | PROT_WRITE,
                 MAP_SHARED | MAP_ANONYMOUS, -1, 0);
    if (gates == MAP_FAILED) die("mmap");
    for (int i = 0; i < 4; i++)
        if (sem_init(&gates[i], 1, 1) < 0) die("sem_init");
    int result = run('A');
    for (int i = 0; i < 4; i++) sem_destroy(&gates[i]);
    munmap(gates, 4 * sizeof(*gates));
    return result;
}
