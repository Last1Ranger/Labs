@echo off
setlocal
set "LAB=%TEMP%\oslab-%RANDOM%-%RANDOM%"
if exist "%LAB%" exit /b 1
mkdir "%LAB%" || exit /b 1
pushd "%LAB%" || exit /b 1
mkdir Test
type nul > test.txt
type nul > Test\test_1.txt
type nul > Test\test_2.txt
for %%N in (1 2) do copy /y "%~dp0sample.docx" "Test\test_%%N.docx" >nul || exit /b 1
dir /b Test
del Test\test_1.txt
del Test\*.docx
del /q Test\*
rd Test
mkdir Test
mkdir Test2
echo Windows command line> Test\test_3.txt
type Test\test_3.txt
dir > Test\save.txt
dir >> Test\save.txt
ver
title OS Lab 1
echo Sample> test_6.txt
move test_6.txt Test\
move *.txt Test\
ren Test\test_6.txt new.txt
findstr /n "Windows" Test\test_3.txt
copy Test\test_3.txt Test\test_7.txt
copy Test\test_7.txt new_test_7.txt
(echo help& echo help& echo test test test)>Test\copy.txt
mkdir Test\subdir
echo nested> Test\subdir\nested.txt
mkdir Test\praktika
copy Test\*.txt Test\praktika\
for /d %%D in (Test\*) do if /i not "%%~nxD"=="praktika" xcopy "%%D" "Test\praktika\%%~nxD\" /E /I /Y
mkdir private
for /f "delims=" %%U in ('whoami') do icacls private /inheritance:r /grant:r "%%U:(OI)(CI)F"
for /f "delims=" %%U in ('whoami') do icacls "Test\new.txt" /grant:r "%%U:(RD,WD,AD,RA,WA,REA,WEA,RC,S)"
attrib +h private
dir /a:h
attrib -h private
prompt [OS Lab] $P$G
color 02
dir Test\praktika /s /b
echo Workspace: %LAB%
popd
endlocal
