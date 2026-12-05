import os
import threading


def show_identity():
    print(f'{threading.current_thread().name}: PID={os.getpid()}, TID={threading.get_native_id()}')


if __name__ == '__main__':
    show_identity()
    worker = threading.Thread(name='worker', target=show_identity)
    worker.start()
    worker.join()
