#!/usr/bin/env bash
set -eu
# Собственный демон пишет подтверждения в канал stdout.
workdir=$(mktemp -d)
cat > "$workdir/service.py" <<'PY'
import os, signal
def reload_config(*_):
    print('SIGHUP: config=' + open('config.txt').read().strip(), flush=True)
signal.signal(signal.SIGHUP, reload_config)
print('service ready, pid=' + str(os.getpid()), flush=True)
while True:
    signal.pause()
PY
cd "$workdir"
echo initial > config.txt
setsid python3 service.py > service.log &
service=$!
trap 'kill "$service" 2>/dev/null || true' EXIT
for ((i=0; i<100; i++)); do
    if grep -q ready service.log; then break; fi
    sleep .02
done
grep ready service.log
ps -f -p "$service"
pgrep -P "$$" -x python3
pstree -p "$service"
top -b -n 1 -p "$service" | head -12
kill -STOP "$service"
ps -o pid,ppid,stat,comm -p "$service"
kill -CONT "$service"
echo updated > config.txt
kill -HUP "$service"
for ((i=0; i<100; i++)); do
    if grep -q 'config=updated' service.log; then break; fi
    sleep .02
done
grep 'config=updated' service.log
kill -TERM "$service"
wait "$service" || test "$?" = 143
trap - EXIT
if ps -p "$service" > /dev/null; then exit 1; fi
echo 'После SIGTERM процесс отсутствует в ps.'
free -h
# Полный перезапуск: после остановки снова запускаем ту же службу.
setsid python3 service.py > restarted.log &
service=$!
trap 'kill "$service" 2>/dev/null || true' EXIT
for ((i=0; i<100; i++)); do
    if grep -q ready restarted.log; then break; fi
    sleep .02
done
echo "Перезапуск службы:"
grep ready restarted.log
kill -TERM "$service"
wait "$service" || test "$?" = 143
trap - EXIT
