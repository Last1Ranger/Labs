import os

size = os.sysconf('SC_PAGE_SIZE')
print('page size (bytes):', size)
print('physical pages:', os.sysconf('SC_PHYS_PAGES'))
print('free physical pages:', os.sysconf('SC_AVPHYS_PAGES'))
