"""Четыре модели прерываний для Linux. Ввод только из текущего терминала."""
import argparse
import curses
import signal
import time


def keyboard(screen, mode, period):
    curses.noecho()
    screen.keypad(True)
    screen.timeout(50)
    buffer = []
    sequence = 0
    batch = 0
    deadline = time.monotonic() + period
    history = []

    def record(line):
        history.append(line)
        del history[:-16]

    while True:
        screen.erase()
        lines = [f'{mode} | q: exit | F10: emergency (hotkey mode)',
                 f'work ticks={sequence} buffered={len(buffer)}'] + history
        rows, cols = screen.getmaxyx()
        for index, line in enumerate(lines[:rows]):
            screen.addnstr(index, 0, line, max(0, cols - 1))
        screen.refresh()
        key = screen.getch()
        if key == ord('q'):
            # Перед выходом отправляем последний неполный пакет.
            if mode == 'buffer' and buffer:
                record('final batch: ' + ' '.join(buffer))
            return history + ['q -> interrupted']
        if key != -1:
            label = curses.keyname(key).decode('ascii', 'replace')
            if mode == 'buffer':
                buffer.append(label)
            elif mode == 'hotkey' and key == curses.KEY_F10:
                sequence = 0
                record('F10 -> emergency reset of work counter')
            else:
                record('standard handler: ' + label)
        sequence += 1
        now = time.monotonic()
        if mode == 'buffer' and now >= deadline:
            batch += 1
            record(f'batch {batch}: ' + (' '.join(buffer) or '(empty)'))
            buffer.clear()
            deadline += (int((now - deadline) / period) + 1) * period


def timer(count):
    interval = 20
    # Блокировка до sigwait исключает потерю сигнала между ожиданиями.
    previous = signal.pthread_sigmask(signal.SIG_BLOCK, {signal.SIGALRM})
    try:
        start = time.monotonic()
        signal.setitimer(signal.ITIMER_REAL, interval, interval)
        print('ITIMER_REAL armed: 20 s', flush=True)
        ticks = 0
        while count == 0 or ticks < count:
            signal.sigwait({signal.SIGALRM})
            ticks += 1
            print(f'tick={ticks} elapsed={time.monotonic()-start:.1f} s', flush=True)
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.pthread_sigmask(signal.SIG_SETMASK, previous)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['interrupt', 'buffer', 'hotkey', 'timer'])
    parser.add_argument('--hz', type=float, default=1, help='частота выдачи буфера, Гц')
    parser.add_argument('--count', type=int, default=0, help='число тактов таймера, 0 — бесконечно')
    args = parser.parse_args()
    if not 0 < args.hz <= 20 or args.count < 0:
        parser.error('0 < hz <= 20, count >= 0')
    if args.mode == 'timer':
        timer(args.count)
    else:
        for line in curses.wrapper(keyboard, args.mode, 1 / args.hz):
            print(line)
