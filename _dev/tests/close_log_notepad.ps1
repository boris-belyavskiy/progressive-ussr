# Closes the Notepad that the game itself opens at the start in the mode -debug (it shows error.log). The path is garbled
# there (the folder of the documents in a wrong code page, "/logs/" with a forward slash), so Notepad shows the box
# "The system cannot find the path specified" and stays after the game is killed; Steam goes on counting the game as
# running while this child process of the game is alive (11 December 2026, the error file, case 30).
# Only the Notepad of that exact command line is closed (the shell "notepad" and its window process), never another one.
# Called by run_test.sh: the file is read as text and run as a script block (no execution policy needed).
$ErrorActionPreference = 'SilentlyContinue'
$all = Get-CimInstance Win32_Process
$mine = $all | Where-Object { $_.Name -eq 'notepad.exe' -and $_.CommandLine -like '*Hearts of Iron IV/logs/error.log*' }
foreach ($w in $mine) {
    $all | Where-Object { $_.Name -eq 'notepad.exe' -and $_.ParentProcessId -eq $w.ProcessId } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
    Stop-Process -Id $w.ProcessId -Force
}
