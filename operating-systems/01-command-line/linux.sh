#!/usr/bin/env bash
set -eu
script_dir=$(cd -- "$(dirname -- "$0")" && pwd)
lab=$(mktemp -d)
cd "$lab"
echo "Рабочая папка: $lab"
help -s help
mkdir Test
touch test.txt Test/test_{1,2}.txt
for n in 1 2; do cp "$script_dir/sample.docx" "Test/test_$n.docx"; done
ls Test
rm Test/test_1.txt Test/*.docx
rm Test/*
rmdir Test
mkdir Test Test2
echo 'Поиск строки Linux' > Test/test_3.txt
cat Test/test_3.txt
ls > Test/save.txt
ls >> Test/save.txt
uname -sr
touch test_6.txt
mv test_6.txt Test/
mv ./*.txt Test/
mv Test/test_6.txt Test/new.txt
grep -n Linux Test/test_3.txt
cp Test/test_3.txt Test/test_7.txt
cp Test/test_7.txt new_test_7.txt
cat > Test/copy.txt <<'END'
help
help
test test test
END
mkdir -p Test/subdir
echo 'Пример' > Test/subdir/nested.txt
mkdir Test/praktika
cp Test/*.txt Test/praktika/
find Test -mindepth 1 -maxdepth 1 -type d ! -name praktika -exec cp -R -t Test/praktika -- {} +
mkdir -m 700 private
mv private .private
ls -d .private
mv .private private
chmod 600 Test/new.txt
setfacl -m g::r--,m::r-- Test/new.txt
getfacl -c Test/new.txt
# Запись default ACL наследуется новыми объектами.
setfacl -m d:u::rwx,d:g::---,d:o::--- private
touch private/inherited
getfacl -c private private/inherited
df -h .
if compgen -G '/sys/class/power_supply/BAT*/capacity' >/dev/null; then
    cat /sys/class/power_supply/BAT*/capacity
fi
getent ahostsv4 mail.ru | awk 'NR==1 {print "mail.ru", $1}'
find Test/praktika -type f | sort
