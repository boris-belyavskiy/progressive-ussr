#!/bin/bash
# In-game test without hands (Git Bash).
#
#   bash _dev/tests/run_test.sh <scenario: A..Z, then ZA, ZB...> <tag> <speed 3|4> [seconds]
#   e.g.  bash _dev/tests/run_test.sh F LUX 4 480      (the AI plays the USSR on our path)
#         bash _dev/tests/run_test.sh B SOV 3 90       (civil war)
#         bash _dev/tests/run_test.sh ZX SOV 4 150 1939   (the scenario of 1939: the fifth parameter 1939 moves the date of the
#                                                         bookmark that -start_tag starts, for the run only; the file is put back)
#
# Copies test_<X>.txt into common/on_actions, starts the game straight into a new game as <tag>,
# waits, copies the logs to _dev/tests/logs/<X>/, closes the game, removes the test file.
# The user's own files (mods list, autosave, continue file) are saved before the run and put back.
# The game window appears on the screen while the test runs - warn the author first.
# Speed 5 and speeds below 3 leave the game paused (handy for a look at the screen: speed 5 and a long time;
# the script ends as soon as the game is closed).
HERE="$(cd "$(dirname "$0")" && pwd)"
MOD="$(cd "$HERE/../.." && pwd)"
D="$(cd "$MOD/../.." && pwd)"                      # ...\Paradox Interactive\Hearts of Iron IV
if [ ! -f "$D/dlc_load.json" ]; then               # the mod folder was reached through a link outside the user folder
  D="$(cygpath -u "$USERPROFILE")/OneDrive/Документы/Paradox Interactive/Hearts of Iron IV"
fi
if [ ! -f "$D/dlc_load.json" ] || [ ! -d "$D/save games" ]; then
  # never start the game without the user folder: the user's autosave could not be saved and put back
  echo "ERROR: the user folder of the game was not found ($D) - nothing was started."
  exit 1
fi
G="/c/Program Files (x86)/Steam/steamapps/common/Hearts of Iron IV"
T="$1"; TAG="${2:-SOV}"; SPEED="${3:-4}"; MAXT="${4:-240}"; MODE="${5:-}"
[ -f "$HERE/test_$T.txt" ] || { echo "ERROR: no scenario file test_$T.txt - nothing was started."; exit 1; }
if tasklist 2>/dev/null | grep -qi "hoi4.exe"; then
  echo "ERROR: the game is already running - nothing was started."; exit 1
fi
# The mode -debug makes the game open its error.log in Notepad at the start. The path is garbled there, so Notepad shows
# "the system cannot find the path" and stays after the game is killed (one box per run), and Steam counts the game as
# running while this child of the game is alive. close_log_notepad.ps1 closes only that Notepad (case 30 in the error file).
# (the script is read as text and run as a block: "-Command - < file" did not work from Git Bash, 11 December)
close_log_notepad() {
  powershell.exe -NoProfile -NonInteractive -Command "& ([scriptblock]::Create((Get-Content -Raw -LiteralPath '$(cygpath -w "$HERE/close_log_notepad.ps1")')))" > /dev/null 2>&1
}
close_log_notepad   # boxes left by earlier runs
OUT="$HERE/logs/$T"; KEEP="$HERE/logs/_keep"
mkdir -p "$OUT" "$KEEP"; rm -f "$KEEP"/* "$OUT"/*

cp "$D/dlc_load.json" "$KEEP/dlc_load.json"
for f in "save games/autosave_temp.hoi4" "save games/autosave.hoi4" "continue_game.json" "continue_game.temp" "settings.txt"; do
  [ -f "$D/$f" ] && cp "$D/$f" "$KEEP/"
done
grep -q "mod/progressive_ussr.mod" "$D/dlc_load.json" || \
  printf '{"enabled_mods":["mod/progressive_ussr.mod"],"disabled_dlcs":[]}' > "$D/dlc_load.json"

cp "$HERE/test_$T.txt" "$MOD/common/on_actions/zz_PUSSR_test.txt"
# the scenario of 1939 without hands (13 December 2026): -start_tag starts the default bookmark, which is ours (the screen of 1936,
# common/bookmarks/the_gathering_storm.txt, generated); for the run its date is 1939.8.14.12, the file is put back after it and by trap
BM="$MOD/common/bookmarks/the_gathering_storm.txt"
if [ "$MODE" = "1939" ]; then
  cp "$BM" "$KEEP/the_gathering_storm.txt.orig"
  trap 'cp "$KEEP/the_gathering_storm.txt.orig" "$BM" 2>/dev/null; rm -f "$MOD/common/on_actions/zz_PUSSR_test.txt"' EXIT
  sed -i 's/date = 1936.1.1.12/date = 1939.8.14.12/' "$BM"
  grep -q "date = 1939.8.14.12" "$BM" || { echo "ERROR: the date of the bookmark was not changed - nothing was started."; cp "$KEEP/the_gathering_storm.txt.orig" "$BM"; exit 1; }
fi
# the output of the game goes nowhere: a game or a Notepad that inherited the pipe of this script kept a pipeline
# ("... | tail") open after the run was over
( cd "$G" && ./hoi4.exe -debug -start_tag="$TAG" -start_speed="$SPEED" ) > /dev/null 2>&1 &
# wait until the time is up or the game is closed (so a manual session can end early)
SECONDS=0; sleep 25   # SECONDS is the clock of bash: the time of close_log_notepad is counted too
while [ "$SECONDS" -lt "$MAXT" ] && tasklist 2>/dev/null | grep -qi "hoi4.exe"; do close_log_notepad; sleep 5; done
cp "$D/logs/error.log" "$D/logs/game.log" "$D/logs/system.log" "$OUT/" 2>/dev/null
taskkill //IM hoi4.exe //T //F > /dev/null 2>&1
close_log_notepad
for i in 1 2 3 4 5 6 7 8 9 10; do tasklist 2>/dev/null | grep -qi "hoi4.exe" || break; sleep 3; done
sleep 3
rm -f "$MOD/common/on_actions/zz_PUSSR_test.txt"
[ "$MODE" = "1939" ] && cp "$KEEP/the_gathering_storm.txt.orig" "$BM"

cp "$KEEP/dlc_load.json" "$D/dlc_load.json"
rm -f "$D/save games/autosave_temp.hoi4" "$D/save games/autosave.hoi4"
for f in autosave_temp.hoi4 autosave.hoi4; do [ -f "$KEEP/$f" ] && cp "$KEEP/$f" "$D/save games/"; done
# settings.txt: a run with the mod rewrites the list of the chosen loading screens (15.12.2026)
for f in continue_game.json continue_game.temp settings.txt; do [ -f "$KEEP/$f" ] && cp "$KEEP/$f" "$D/"; done

# the game drops a mod it cannot match with dlc_load.json silently, with an empty error.log (16.12.2026)
grep -q "Active Mod Count: 1" "$OUT/system.log" 2>/dev/null \
  || echo "ERROR: system.log has no 'Active Mod Count: 1' - the game started without the mod, the run tells nothing"
echo "=== whole game.log: PUSSRTEST lines $(grep -c PUSSRTEST "$OUT/game.log"), of them ERROR $(grep -c 'PUSSRTEST ERROR' "$OUT/game.log") (below only the first 200 lines are printed)"
grep "PUSSRTEST ERROR" "$OUT/game.log" | head -20
echo "=== test output (game.log)"
grep "PUSSRTEST" "$OUT/game.log" | sed -E 's/^(\[[0-9:]+\]\[[0-9.]+\]: )*\[[0-9:]+\]\[([0-9.]+)\]: /\2 /' | head -200
echo "=== errors that are not known noise (error.log)"
grep -v "scripted_localisation_countries_RU_loc\|Failed to rename\|AI tried to post" "$OUT/error.log" \
  | sed -E 's/^\[[0-9:]+\]\[[0-9.a-z_]+\]: //' | cut -c1-220 | sort | uniq -c | sort -rn | head -30
