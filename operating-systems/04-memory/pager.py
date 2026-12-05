"""Постраничная память двух процессов с вытеснением LRU и дисковым файлом."""
import argparse
import random
import tempfile
import time

PAGE_SIZE = 8
PROCESSES = 2
PAGES = 4


class Pager:
    def __init__(self, disk, frames=3):
        self.disk = disk
        self.ram = [bytearray(PAGE_SIZE) for _ in range(frames)]
        self.owner = [None] * frames
        self.used = [0] * frames
        self.table = [[None] * PAGES for _ in range(PROCESSES)]
        self.clock = self.faults = 0
        disk.write(bytes(PROCESSES * PAGES * PAGE_SIZE))
        disk.flush()

    def locate(self, pid, page):
        frame = self.table[pid][page]
        if frame is not None:
            return frame, 'hit'
        self.faults += 1
        frame = min(range(len(self.ram)), key=self.used.__getitem__)
        victim = self.owner[frame]
        event = 'fault'
        if victim is not None:
            old_pid, old_page = victim
            self.disk.seek((old_pid * PAGES + old_page) * PAGE_SIZE)
            self.disk.write(self.ram[frame])
            self.table[old_pid][old_page] = None
            event += f', evict P{old_pid}:{old_page}'
        self.disk.seek((pid * PAGES + page) * PAGE_SIZE)
        self.ram[frame][:] = self.disk.read(PAGE_SIZE)
        self.owner[frame] = (pid, page)
        self.table[pid][page] = frame
        return frame, event

    def access(self, pid, address, value=None):
        page, offset = divmod(address, PAGE_SIZE)
        frame, event = self.locate(pid, page)
        self.clock += 1
        self.used[frame] = self.clock
        if value is not None:
            self.ram[frame][offset] = value
        return self.ram[frame][offset], frame * PAGE_SIZE + offset, event

    def snapshot(self):
        tables = ' '.join(f'P{i}={row}' for i, row in enumerate(self.table))
        frames = ' '.join(f'{owner}:{data.hex()}' for owner, data in zip(self.owner, self.ram))
        self.disk.seek(0)
        backing = [self.disk.read(PAGE_SIZE).hex() for _ in range(PROCESSES * PAGES)]
        print('  tables', tables, '\n  RAM', frames)
        for i in range(PROCESSES):
            print(f'  disk P{i}', ' '.join(backing[i * PAGES:(i + 1) * PAGES]), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--steps', type=int, default=12)
    parser.add_argument('--seed', type=int, default=7)
    parser.add_argument('--delay', type=float, default=0.2)
    args = parser.parse_args()
    if args.steps < 1 or args.delay < 0:
        parser.error('steps >= 1, delay >= 0')
    rng = random.Random(args.seed)
    with tempfile.NamedTemporaryFile(prefix='pages-', suffix='.bin', delete=False) as disk:
        model = Pager(disk)
        print(f'Backing file: {disk.name}')
        for step in range(args.steps):
            pid = rng.randrange(PROCESSES)
            address = rng.randrange(PAGES * PAGE_SIZE)
            value = rng.randrange(1, 256) if rng.choice([True, False]) else None
            result, physical, event = model.access(pid, address, value)
            print(f'{step+1:02} P{pid} VA={address} PA={physical} '
                  f'{"read" if value is None else "write"}={result} {event}')
            model.snapshot()
            time.sleep(args.delay)
        print(f'accesses={model.clock}, faults={model.faults}, hits={model.clock-model.faults}')
