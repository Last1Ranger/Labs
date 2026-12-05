#!/bin/sh
set -eu
if [ "$(id -u)" = 0 ]; then
    echo "Запустите от обычного пользователя — владельца каталога." >&2
    exit 2
fi
base=$(mktemp -d "${TMPDIR:-/tmp}/permissions.XXXXXX")
cd "$base"
trap 'chmod 700 dir1; cd /; rm -r "$base"' EXIT
mkdir dir1
printf '#!/bin/sh\necho "script executed"\n' > dir1/test.sh
chmod 500 dir1/test.sh
id
stat -c '%A %n' dir1 dir1/test.sh
./dir1/test.sh

attempt() {
    if "$@" >/dev/null 2>&1; then printf ' +'; else printf ' -'; fi
}
create() { echo test > dir1/file1; }
append() { echo '# test' >> dir1/test.sh; }
for mode in 000 700; do
    chmod "$mode" dir1
    echo "mode=$mode (list / create / read / rename / delete)"
    attempt ls -l dir1
    attempt create
    attempt cat dir1/test.sh
    attempt mv dir1/file1 dir1/file2
    attempt rm dir1/file2
    echo
done
echo 'dir file | unlink write read list rename exec'
for file in 000 100 200 300 400 500 600 700; do
    for dir in 000 100 200 300 400 500 600 700; do
        chmod 700 dir1
        chmod "$file" dir1/test.sh
        # Отдельные имена нужны для независимой проверки mv и rm.
        touch dir1/to-remove dir1/to-move
        chmod "$file" dir1/to-remove dir1/to-move
        chmod "$dir" dir1
        printf '%s %s |' "$dir" "$file"
        attempt rm -f dir1/to-remove
        attempt append
        attempt cat dir1/test.sh
        attempt ls -l dir1
        attempt mv -f dir1/to-move dir1/moved
        attempt ./dir1/test.sh
        echo
    done
done
