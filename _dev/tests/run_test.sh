#!/bin/bash
# In-game test without hands (Git Bash).
#
#   bash _dev/tests/run_test.sh <scenario: A..Z, then ZA, ZB...> <tag> <speed 3|4> [seconds]
#   e.g.  bash _dev/tests/run_test.sh F LUX 4 480      (the AI plays the USSR on our path)
#         bash _dev/tests/run_test.sh B SOV 3 90       (civil war)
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
T="$1"; TAG="${2:-SOV}"; SPEED="${3:-4}"; MAXT="${4:-240}"
OUT="$HERE/logs/$T"; KEEP="$HERE/logs/_keep"
mkdir -p "$OUT" "$KEEP"; rm -f "$KEEP"/* "$OUT"/*

cp "$D/dlc_load.json" "$KEEP/dlc_load.json"
for f in "save games/autosave_temp.hoi4" "save games/autosave.hoi4" "continue_game.json" "continue_game.temp"; do
  [ -f "$D/$f" ] && cp "$D/$f" "$KEEP/"
done
grep -q "mod/progressive_ussr.mod" "$D/dlc_load.json" || \
  printf '{"enabled_mods":["mod/progressive_ussr.mod"],"disabled_dlcs":[]}' > "$D/dlc_load.json"

cp "$HERE/test_$T.txt" "$MOD/common/on_actions/zz_PUSSR_test.txt"
( cd "$G" && ./hoi4.exe -debug -start_tag="$TAG" -start_speed="$SPEED" ) &
# wait until the time is up or the game is closed (so a manual session can end early)
sleep 25; WAITED=25
while [ "$WAITED" -lt "$MAXT" ] && tasklist 2>/dev/null | grep -qi "hoi4.exe"; do sleep 5; WAITED=$((WAITED+5)); done
cp "$D/logs/error.log" "$D/logs/game.log" "$D/logs/system.log" "$OUT/" 2>/dev/null
taskkill //IM hoi4.exe //F > /dev/null 2>&1
sleep 3
rm -f "$MOD/common/on_actions/zz_PUSSR_test.txt"

cp "$KEEP/dlc_load.json" "$D/dlc_load.json"
rm -f "$D/save games/autosave_temp.hoi4" "$D/save games/autosave.hoi4"
for f in autosave_temp.hoi4 autosave.hoi4; do [ -f "$KEEP/$f" ] && cp "$KEEP/$f" "$D/save games/"; done
for f in continue_game.json continue_game.temp; do [ -f "$KEEP/$f" ] && cp "$KEEP/$f" "$D/"; done

echo "=== whole game.log: PUSSRTEST lines $(grep -c PUSSRTEST "$OUT/game.log"), of them ERROR $(grep -c 'PUSSRTEST ERROR' "$OUT/game.log") (below only the first 200 lines are printed)"
grep "PUSSRTEST ERROR" "$OUT/game.log" | head -20
echo "=== test output (game.log)"
grep "PUSSRTEST" "$OUT/game.log" | sed -E 's/^(\[[0-9:]+\]\[[0-9.]+\]: )*\[[0-9:]+\]\[([0-9.]+)\]: /\2 /' | head -200
echo "=== errors that are not known noise (error.log)"
grep -v "scripted_localisation_countries_RU_loc\|Failed to rename\|AI tried to post" "$OUT/error.log" \
  | sed -E 's/^\[[0-9:]+\]\[[0-9.a-z_]+\]: //' | cut -c1-220 | sort | uniq -c | sort -rn | head -30
