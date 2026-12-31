"""Build the generated files of the Progressive USSR mod (v0.7+).

    py -I -X utf8 _dev/build.py            (then: py -I -X utf8 _dev/validate.py)
    Optional: --game "<path to Hearts of Iron IV>"

HOI4 can only override whole files, so these vanilla files are regenerated from the installed game
(vanilla itself is never touched; pristine copies are kept in _dev/vanilla/<game version>/):

  events/NSB_Soviet.txt
      vanilla + the pictures of the start of Stalin's paranoia and of the cancelled third five-year plan are the
      author's photos on our path
  localisation/russian/replace/PUSSR_vanilla_fixes_l_russian.yml
      not a whole file: the Russian texts of the game that say "Средняя Азия", with "Центральная" instead
  common/national_focus/soviet.txt
  common/national_focus/spain.txt
  events/LAR_Spain.txt
      vanilla + the exile branch "Beaten but not defeated" is hidden for good
              + our root focus takes its place (a shared focus, mutually exclusive with "The Path of
                Marxism-Leninism"); taking it loads our own tree, so every vanilla branch is gone
              + the vanilla branches outside the two political paths (industry, army, navy, air) become shared
                focuses: our tree lists them too, hidden, so that those already taken stay completed
  common/scripted_effects/SOV_scripted_effects.txt
      vanilla + one hook line in the effects the vanilla purge events / inspections call, so that purges
                change the army / navy support of our opposition "as in vanilla"
  history/countries/SOV - Soviet union.txt
      vanilla + the hero (the Traveller) is recruited at game start (advisor role: the character file); on our
                path Stalin's paranoia starts on day 71 on every path (vanilla: day 90-100)
  common/characters/SOV.txt
      vanilla + our focus 12 makes Stalin's opponents (the exile groups and Trotsky) available as advisors,
                and our "Plan of Socialist Development" makes Kaganovich available
  common/characters/POL.txt
      vanilla + Gomulka carries our copy of the trait soviet_thaw (autonomy gain -0.5)
  interface/countryconstructionsview.gui
      vanilla + the headers of the building groups stand in the middle of their plates (two lines in Russian)
  interface/nationalfocusview.gui
      vanilla + a scroll bar on the description of a focus (long descriptions were cut off)
  common/decisions/SOV.txt, common/decisions/categories/SOV_decision_categories.txt
      vanilla + our social focuses open the agitprop window, its campaigns and the Komsomol campaigns;
                our "National Academies of Sciences" opens the decisions of the national academies
  common/scripted_localisation/NSB_soviet_scripted_loc.txt
      vanilla + the texts of the locked slots of the propaganda window name our focuses on our path, and
                the tooltips of the five year plan name our plan once it is in force
  common/ideas/SOV.txt
      vanilla + our focuses "Reorganise Gosplan" and the railways open the concerns Gosproyektstroy and the
                Soviet Railways; the pictures of 64 ideas are the author's icons (_dev/src/PUSSR_art.py, MODIFIER_ICONS)
  common/ideas/_economic.txt
      vanilla + our law "Socialist Economy" opens the trade laws Limited Exports and Closed Economy (the author, 14 December
                2026: in vanilla they are opened by the mobilisation laws, which our law replaces)
  common/dynamic_modifiers/0_dynamic_modifiers.txt
      vanilla + the icons of 24 Soviet national spirits and modifiers of areas are the author's (MODIFIER_ICONS)
  common/ideas/_event.txt, GER.txt, japan.txt, air_spirits.txt, army_spirits.txt, austria.txt, brazil.txt, ethiopia.txt,
  spain_nationalist.txt, spain_republic.txt, czechoslovakia.txt, finland.txt, yugoslavia.txt
      vanilla + the pictures of 15 ideas that the USSR gets from the branches of other countries are the author's
                (MODIFIER_ICONS, group foreign); the icon changes for everyone who gets these ideas
  interface/special_projects/scientist_roster.gui, facility_roster.gui
      vanilla + room for the fifth area of special projects (sort buttons, levels of a scientist)

Our own focus tree, generated from _dev/src/PUSSR_focuses*.txt:

  common/national_focus/PUSSR_focus_tree.txt   the root (shared with the vanilla tree) and our branches; the
                                               window of continuous focuses stands in the top left corner

Files of our own generated from _dev/src/PUSSR_zones.py (zones and macro-regions) and from vanilla SOV.txt:

  common/scripted_triggers/PUSSR_generated_triggers.txt        zone / macro-region state lists
  common/scripted_effects/PUSSR_generated_effects.txt          zone weights, terror unlock, random regions
  common/scripted_localisation/PUSSR_generated_scripted_loc.txt   macro-region name of a state
  common/decisions/PUSSR_generated_decisions.txt               recruitment (4 zones), Stalin's terror (10 regions),
                                                               map markers, Stalin's focus missions (from vanilla)

Files generated from _dev/src/PUSSR_identity.py (the look and the alias of the hero):

  interface/PUSSR_identity.gui, common/scripted_guis/PUSSR_identity_scripted_gui.txt   the two windows
  common/scripted_localisation/PUSSR_generated_name_loc.txt    the alias, letter by letter
  interface/PUSSR_portraits.gfx, PUSSR_goals.gfx, PUSSR_decisions.gfx, PUSSR_identity.gfx   sprites, one per look

Generated from _dev/src/PUSSR_art.py (MODIFIER_ICONS):

  interface/PUSSR_modifier_icons.gfx   the sprites of the icons of national spirits, laws and modifiers of areas

Never edit generated files by hand: edit _dev/src or this script and rebuild.
"""
import argparse
import glob
import json
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, 'tools'))
sys.path.insert(0, os.path.join(HERE, 'src'))
from pdx import parse, get, first  # noqa: E402
import PUSSR_zones as Z  # noqa: E402
import PUSSR_identity as ID  # noqa: E402
import PUSSR_diplomacy as DP  # noqa: E402
import PUSSR_diplomacy_score as SC  # noqa: E402
import PUSSR_state_names as SN  # noqa: E402
import PUSSR_loc_science as LS  # noqa: E402
import PUSSR_art as ART  # noqa: E402
import PUSSR_start as ST  # noqa: E402
import PUSSR_loc_start as LSTART  # noqa: E402

DEFAULT_GAME = r"C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV"

OUR_ROOT = 'PUSSR_critical_theory'
EXILE_ROOT = 'SOV_beaten_but_not_defeated'   # vanilla branch our root replaces
PATH = 'SOV_the_path_of_marxism_leninism'
OUR_TREE = 'PUSSR_focus_tree'
OUR_TREE_FILE = 'common/national_focus/PUSSR_focus_tree.txt'
ROOT_X_MARK = 'x = 0 # PUSSR_ROOT_X'
# the window of continuous focuses in our tree: its top left corner and size, and one cell of the focus grid
# (pixels; size and cell as in vanilla interface/nationalfocusview.gui). validate.py keeps the same numbers.
CONT_POS = (50, 100)
CONT_SIZE = (770, 380)
CELL = (96, 130)

VANILLA_HEADER = (
    "# =====================================================================\n"
    "# GENERATED by progressive_ussr/_dev/build.py from vanilla HOI4 {ver}.\n"
    "# DO NOT EDIT BY HAND - edit _dev/src or _dev/build.py and rebuild.\n"
    "# =====================================================================\n"
)
TREE_HEADER = (
    "# =====================================================================\n"
    "# GENERATED by progressive_ussr/_dev/build.py from _dev/src/PUSSR_focuses*.txt.\n"
    "# DO NOT EDIT BY HAND - edit the source and rebuild.\n"
    "# =====================================================================\n"
)
OWN_HEADER = (
    "# =====================================================================\n"
    "# GENERATED by progressive_ussr/_dev/build.py from _dev/src/PUSSR_zones.py.\n"
    "# DO NOT EDIT BY HAND - edit the source and rebuild.\n"
    "# =====================================================================\n"
)

# Vanilla effects that get a hook (vanilla effect -> our effect). The vanilla body only works for the
# three vanilla oppositions (SOV_is_opposition), ours runs when PUSSR_is_collective_opposition is true.
EFFECT_HOOKS = {
    'SOV_increase_opposition_army_support_small': 'PUSSR_increase_army_support_small_effect',
    'SOV_increase_opposition_navy_support_small': 'PUSSR_increase_navy_support_small_effect',
    'SOV_decrease_all_opposition_army': 'PUSSR_decrease_army_support_effect',
    'SOV_decrease_all_opposition_navy': 'PUSSR_decrease_navy_support_effect',
    # Stalin's checks of the administration, army, navy and air force (D-115, D-116): the two random purges only
    # propose one and mark it for 14 days; the effects every confirming event option calls (the purged portraits,
    # the paranoia drop by the rank of the executed - the latter also in the one that executes the accuser) take
    # the mark off and bring five regions to the opposition. A cancelled purge gives nothing: the mark runs out.
    'SOV_manage_a_regular_purge_effect': 'PUSSR_mark_stalin_purge_effect',
    'SOV_manage_a_great_purge_effect': 'PUSSR_mark_stalin_purge_effect',
    'SOV_paranoia_update_portraits_ui': 'PUSSR_stalin_purge_regions_effect',
    'SOV_paranoia_decrease_based_on_unit_leader_level_effect': 'PUSSR_stalin_purge_regions_effect',
    # the accused general / admiral of a random purge is named by our lot (Boris, 26 December): the dice of the game
    # picked Zhukov first in every game
    'SOV_regular_purge_general_accused_effect': 'PUSSR_purge_lot_army_effect',
    'SOV_trigger_regular_purge_admiral_accused_effect': 'PUSSR_purge_lot_navy_effect',
}

# Stalin's own focuses, done as timed missions on the vanilla opposition paths. The vanilla missions live in
# the category SOV_soviet_civil_war_dec_cat, which only shows for the three vanilla oppositions (a mission in
# a hidden category is dropped the next day), so build.py copies them into our category:
#   SOV_<x>_mission -> PUSSR_stalin_<x>_mission, vanilla dispatcher event -> our pussr.5
STALIN_MISSIONS = [
    'SOV_the_stalin_constitution_mission', 'SOV_the_zinovyevite_terrorist_center_mission',
    'SOV_the_anti_soviet_trotskyist_center_mission', 'SOV_the_workers_dictatorship_mission',
    'SOV_the_military_conspiracy_mission', 'SOV_socialism_in_one_country_mission',
    'SOV_secure_the_administration_mission', 'SOV_the_bloc_of_rights_and_trotskyites_mission',
    'SOV_behead_the_snake_mission',
]
VANILLA_DISPATCHER = 'NSB_soviet_civil_war_common.005'
OUR_DISPATCHER = 'pussr.5'
# Moscow trials whose defendants we may have sent into exile: mission -> (flag set by our exile decision,
# our event that replaces the trial). Stalin still finishes his focus (paranoia +30 as in vanilla), but the
# ringleaders are abroad: the event has one option - paranoia -50 (as the vanilla trial) and five more regions.
TRIALS = {
    'SOV_the_zinovyevite_terrorist_center_mission': ('PUSSR_zinovyevites_exiled_flag', 'pussr.21'),
    'SOV_the_anti_soviet_trotskyist_center_mission': ('PUSSR_left_exiled_flag', 'pussr.22'),
    'SOV_the_bloc_of_rights_and_trotskyites_mission': ('PUSSR_right_exiled_flag', 'pussr.23'),
}
TRIAL_INSTEAD = ('custom_effect_tooltip = PUSSR_trial_in_absentia_tt\n'
                 '\t\t\t\thidden_effect = {{ country_event = {{ id = {event} }} }}')


def stalin_mission_id(vanilla_id):
    return 'PUSSR_stalin_' + vanilla_id[len('SOV_'):]


MACRO_NAMES = {  # for comments only
    'ukraine': 'Ukraine', 'belarus': 'Belarus', 'great_russia': 'Great Russia', 'north': 'the North',
    'volga': 'the Volga region', 'caucasus': 'the Caucasus', 'urals': 'the Urals', 'siberia': 'Siberia',
    'steppe': 'the Steppe', 'far_east': 'the Far East',
}
ZONE_ORDER = ('red', 'yellow', 'green', 'blue')  # highest weight first
# Focus 48 "Adaptation to the Theatre of War" (the author, 6 December): the regions have no cold or hot property, so the
# macro-regions of PUSSR_zones.py stand in. Cold: the North, Great Russia, Siberia and (the author's addition the same
# day: almost all of the USSR is cold) the Urals, the Volga region, the Far East; hot: the Steppe.
COLD_MACROS = ('north', 'great_russia', 'siberia', 'urals', 'volga', 'far_east')
HOT_MACROS = ('steppe',)
CLIMATE_BATTALIONS = 100  # about 100 thousand troops: a battalion is about a thousand men


# ---------------------------------------------------------------- text structure helpers
def scan_blocks(text):
    """Return list of nodes (key, key_start, open_idx, close_idx, depth) for every `key = {` block."""
    nodes = []
    stack = []
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c == '#':
            j = text.find('\n', i)
            i = n if j < 0 else j
            continue
        if c == '"':
            j = i + 1
            while j < n and text[j] != '"':
                j += 2 if text[j] == '\\' else 1
            i = j + 1
            continue
        if c == '{':
            k = i - 1
            while k >= 0 and text[k] in ' \t\r\n':
                k -= 1
            key, ks = None, None
            if k >= 0 and text[k] == '=':
                k -= 1
                while k >= 0 and text[k] in ' \t\r\n':
                    k -= 1
                e = k + 1
                while k >= 0 and not text[k].isspace() and text[k] not in '{}=':
                    k -= 1
                key, ks = text[k + 1:e], k + 1
            stack.append([key, ks, i, None, len(stack)])
            i += 1
            continue
        if c == '}':
            node = stack.pop()
            node[3] = i
            nodes.append(tuple(node))
            i += 1
            continue
        i += 1
    if stack:
        raise SyntaxError('unclosed block')
    nodes.sort(key=lambda x: x[2])
    return nodes


def children(nodes, parent):
    _, _, o, c, d = parent
    return [x for x in nodes if o < x[2] < c and x[4] == d + 1]


def focus_blocks(text, nodes):
    tree = [x for x in nodes if x[0] == 'focus_tree' and x[4] == 0][0]
    out = {}
    for f in children(nodes, tree):
        if f[0] != 'focus':
            continue
        m = re.search(r'(?m)^\s*id\s*=\s*([A-Za-z0-9_]+)', text[f[2]:f[3]])
        if m:
            out[m.group(1)] = f
    return tree, out


def apply_edits(text, edits):
    for s, e, r in sorted(edits, key=lambda x: (x[0], x[1]), reverse=True):
        text = text[:s] + r + text[e:]
    return text


def set_icons(text, label, wanted, depth, field, mark=True):
    """Point the blocks `key = { ... }` of the given depth at our pictures: the line `field = value` of the very block
    (field: `picture` of an idea, `icon` of a dynamic modifier). wanted: {key: value}. A key must be found exactly once,
    else the vanilla file changed. A block without the line gets it right after its opening brace. mark: the rest of
    the replaced line (a vanilla comment) is dropped and `# PUSSR` written instead; False keeps it."""
    nodes = scan_blocks(text)
    eol = '\r\n' if '\r\n' in text else '\n'
    edits = []
    for key, value in wanted.items():
        found = [x for x in nodes if x[0] == key and x[4] == depth]
        if len(found) != 1:
            raise SystemExit(f'{label}: {key} found {len(found)} times - vanilla changed?')
        _, _, o, c, _ = found[0]
        inner = [x for x in nodes if o < x[2] < c and x[4] == depth + 1]  # blocks inside: their lines are not ours
        pat = re.compile(r'(?m)^([ \t]*%s[ \t]*=[ \t]*)([^\s#{}]+)([^\r\n]*)' % re.escape(field))
        hits = [m for m in pat.finditer(text, o + 1, c) if not any(x[1] <= m.start() < x[3] for x in inner)]
        tail = ' # PUSSR' if mark else None
        if len(hits) > 1:
            raise SystemExit(f'{label}: {key}: {len(hits)} lines {field} - vanilla changed?')
        if hits:
            m = hits[0]
            if m.group(2) != value:
                edits.append((m.start(), m.end(), m.group(1) + value + (tail if mark else m.group(3))))
        else:
            ind = re.match(r'[ \t]*\r?\n([ \t]*)\S', text[o + 1:])
            indent = ind.group(1) if ind else '\t' * (depth + 1)
            edits.append((o + 1, o + 1, f'{eol}{indent}{field} = {value}{tail or ""}'))
    return apply_edits(text, edits)


def modifier_icon_keys(group):
    """{key: value} of the rows of PUSSR_art.MODIFIER_ICONS: group 4 - the ideas of SOV.txt (value: the picture, the sprite
    without GFX_idea_), group 5 - the vanilla dynamic modifiers (value: the sprite). Our own files (group 3) are edited
    by hand and checked by validate.py."""
    out = {}
    for row in ART.MODIFIER_ICONS:
        picture, name, size = row[:3]
        for key in row[group]:
            out[key] = ART.modifier_sprite(name, size) if group == 5 else f'PUSSR_{name}'
    return out


# ---------------------------------------------------------------- tiny trigger evaluator (focus layout)
def ev(items, completed, flags):
    """AND over the items. Unknown triggers count as true (the branch is assumed visible)."""
    return all(ev_one(k, v, completed, flags) for k, o, v, l in items)


def ev_one(k, v, completed, flags):
    kl = (k or '').lower()
    if kl == 'not':
        return not any(ev_one(k2, v2, completed, flags) for k2, o2, v2, l2 in v)
    if kl == 'and':
        return ev(v, completed, flags)
    if kl == 'or':
        return any(ev_one(k2, v2, completed, flags) for k2, o2, v2, l2 in v)
    if kl in ('if', 'else_if'):
        lim = first(v, 'limit', [])
        rest = [x for x in v if x[0] != 'limit']
        return ev(rest, completed, flags) if ev(lim, completed, flags) else True
    if kl == 'has_completed_focus':
        return v in completed
    if kl == 'has_country_flag':
        return v in flags
    if kl == 'always':
        return v == 'yes'
    return True  # has_game_rule (default HIDE), has_dlc, ...


def layout(text, completed, flags=()):
    """(positions, hidden) of every focus of the tree in the given situation."""
    focuses = {first(f, 'id'): f for f in get(first(parse(text), 'focus_tree'), 'focus')}
    hidden = set()
    for fid, f in focuses.items():
        for a in get(f, 'allow_branch'):
            if isinstance(a, list) and not ev(a, completed, flags):
                hidden.add(fid)
    changed = True
    while changed:  # a hidden focus hides everything that can only be reached through it
        changed = False
        for fid, f in focuses.items():
            if fid in hidden:
                continue
            groups = [get(p, 'focus') for p in get(f, 'prerequisite')]
            if any(g and all(x in hidden for x in g) for g in groups):
                hidden.add(fid)
                changed = True
    cache = {}

    def pos(fid, depth=0):
        if fid not in cache:
            f = focuses[fid]
            x, y = int(first(f, 'x', 0)), int(first(f, 'y', 0))
            for off in get(f, 'offset'):
                if ev(first(off, 'trigger', []), completed, flags):
                    x += int(first(off, 'x', 0))
                    y += int(first(off, 'y', 0))
            r = first(f, 'relative_position_id')
            if r and r in focuses and depth < 60:
                rx, ry = pos(r, depth + 1)
                x, y = x + rx, y + ry
            cache[fid] = (x, y)
        return cache[fid]

    return {fid: pos(fid) for fid in focuses}, hidden


# ---------------------------------------------------------------- focus tree
def hidden_focus_set(text):
    """The exile root and every focus that can only be reached through it."""
    ft = first(parse(text), 'focus_tree')
    prereqs = {first(f, 'id'): [get(p, 'focus') for p in get(f, 'prerequisite')] for f in get(ft, 'focus')}
    hidden = {EXILE_ROOT}
    changed = True
    while changed:
        changed = False
        for fid, groups in prereqs.items():
            if fid in hidden:
                continue
            if any(g and all(x in hidden for x in g) for g in groups):
                hidden.add(fid)
                changed = True
    return hidden


def free_focus_set(text):
    """Vanilla focuses that can be reached without either political path, and the roots among them."""
    ft = first(parse(text), 'focus_tree')
    prereqs = {first(f, 'id'): [get(p, 'focus') for p in get(f, 'prerequisite')] for f in get(ft, 'focus')}
    under = {PATH, EXILE_ROOT}
    changed = True
    while changed:
        changed = False
        for fid, groups in prereqs.items():
            if fid not in under and any(g and all(x in under for x in g) for g in groups):
                under.add(fid)
                changed = True
    free = set(prereqs) - under
    for f in get(ft, 'focus'):
        fid = first(f, 'id')
        if fid not in free:
            continue
        refs = [x for p in get(f, 'prerequisite') for x in get(p, 'focus')]
        refs += [x for m in get(f, 'mutually_exclusive') for x in get(m, 'focus')]
        refs += [first(f, 'relative_position_id')] if first(f, 'relative_position_id') else []
        outside = [r for r in refs if r not in free]
        if outside:
            raise SystemExit(f'soviet.txt: {fid} outside the political paths refers to {outside} - review build.py')
    roots = sorted(fid for fid in free if not prereqs[fid])
    return free, roots


def absolute_position(blocks_by_id, fid):
    """Grid position of a vanilla focus that never moves: no offset anywhere along its chain."""
    x = y = 0
    while fid:
        f = blocks_by_id[fid]
        if get(f, 'offset'):
            raise SystemExit(f'soviet.txt: {fid} moves (offset) - the Path cannot be placed, review build.py')
        x, y = x + int(first(f, 'x', 0)), y + int(first(f, 'y', 0))
        fid = first(f, 'relative_position_id')
    return x, y


def patch_soviet_focus(text, ver):
    hidden = hidden_focus_set(text)
    free, roots = free_focus_set(text)
    nodes = scan_blocks(text)
    tree, blocks = focus_blocks(text, nodes)
    edits = []

    # 1. the exile branch never shows up
    for fid in sorted(hidden):
        f = blocks[fid]
        allow = [x for x in children(nodes, f) if x[0] == 'allow_branch']
        repl = 'allow_branch = { always = no } # PUSSR: replaced by the "Critical Theory" branch'
        if allow:
            a = allow[0]
            edits.append((a[1], a[3] + 1, repl))
        else:
            body_start = f[2] + 1
            m = re.search(r'(?m)^(\s*)id\s*=\s*[A-Za-z0-9_]+[^\n]*\n', text[body_start:f[3]])
            pos = body_start + m.end()
            edits.append((pos, pos, m.group(1).lstrip('\n') + repl + '\n'))

    # 2. "The Path of Marxism-Leninism" and our root exclude each other
    p = blocks[PATH]
    mx = [x for x in children(nodes, p) if x[0] == 'mutually_exclusive'][0]
    edits.append((mx[3], mx[3], f'focus = {OUR_ROOT} '))

    # 3. the branches outside the political paths move out of the tree and become shared focuses: loading our
    #    tree keeps completed shared focuses only. Our tree lists them too, hidden by their roots
    by_id = {first(x, 'id'): x for x in get(first(parse(text), 'focus_tree'), 'focus')}
    for fid, f in blocks.items():  # a focus of the tree cannot stand relative to a shared one: give it x, y
        anchor = first(by_id[fid], 'relative_position_id')
        if fid in free or anchor not in free:
            continue
        ax, ay = absolute_position(by_id, anchor)
        own = {k: [x for x in re.finditer(r'(?m)^\t\t%s\s*=\s*(-?\d+)' % k, text[f[2]:f[3]])] for k in 'xy'}
        rel_line = [x for x in re.finditer(r'(?m)^\t\trelative_position_id\s*=\s*%s[^\n]*' % anchor, text[f[2]:f[3]])]
        if len(own['x']) != 1 or len(own['y']) != 1 or len(rel_line) != 1:
            raise SystemExit(f'soviet.txt: unexpected form of the position of {fid} - review build.py')
        for k, shift in (('x', ax), ('y', ay)):
            m = own[k][0]
            edits.append((f[2] + m.start(1), f[2] + m.end(1), str(int(m.group(1)) + shift)))
        m = rel_line[0]
        edits.append((f[2] + m.start(), f[2] + m.end(), f'\t\t# PUSSR: absolute position, was relative to {anchor}'))

    moved = []
    not_on_our_path = f'NOT = {{ has_completed_focus = {OUR_ROOT} }} # PUSSR: not on our path'
    for fid in sorted(free, key=lambda x: blocks[x][1]):
        f = blocks[fid]
        block = text[f[1]:f[3] + 1]
        if not block.startswith('focus'):
            raise SystemExit(f'soviet.txt: unexpected form of focus {fid}')
        allow = [x for x in children(nodes, f) if x[0] == 'allow_branch']
        if len(allow) > 1:
            raise SystemExit(f'soviet.txt: {fid} has {len(allow)} allow_branch blocks - vanilla changed, review build.py')
        if allow:  # a focus with its own allow_branch is shown even when its parents are hidden (found in testing)
            at = allow[0][2] - f[1] + 1
            block = block[:at] + '\n\t\t\t' + not_on_our_path + block[at:]
        elif fid in roots:  # everything that hangs under a hidden root without a condition of its own goes with it
            m = re.search(r'(?m)^(\s*)id\s*=\s*[A-Za-z0-9_]+[^\n]*\n', block)
            block = (block[:m.end()] + m.group(1).lstrip('\n')
                     + f'allow_branch = {{ NOT = {{ has_completed_focus = {OUR_ROOT} }} }} # PUSSR: not on our path\n'
                     + block[m.end():])
        moved.append('\t' + 'shared_focus' + block[len('focus'):])
        edits.append((f[1], f[3] + 1, f'# PUSSR: {fid} is a shared focus now, see below'))

    # 4. our root stands in the vanilla tree; the rest of our branch lives in OUR_TREE_FILE
    refs = ''.join(f'\tshared_focus = {fid}\n' for fid in roots + [OUR_ROOT])
    edits.append((tree[3], tree[3], f'\n\t# PUSSR: the shared branches; taking {OUR_ROOT} loads {OUR_TREE}\n' + refs))
    edits.append((tree[3] + 1, tree[3] + 1, '\n\n' + '\n\n'.join(moved) + '\n'))
    return VANILLA_HEADER.format(ver=ver) + apply_edits(text, edits), hidden


# ---------------------------------------------------------------- the anti-Stalinist Soviet Union (the author, 24 December 2026)
def anti_stalinist(text, rel, focus, times):
    """Vanilla knows that the Soviet Union is not Stalin's by the opposition focus it has taken; our hero takes none.
    Every check of that focus looks at our flag as well (it is there only after Stalin is removed, so a game without
    our path is the vanilla one). Inside a NOT or an OR the flag stands next to the focus (a NOT of the game is
    "none of"); a check on its own gets an OR. The focus must be named exactly `times` times, or the build stops."""
    own = 'has_country_flag = PUSSR_stalin_removed_flag'
    hits = list(re.finditer(r'has_completed_focus\s*=\s*%s\b' % focus, text))
    if len(hits) != times:
        raise SystemExit(f'{rel}: {focus} is checked {len(hits)} times, not {times} - vanilla changed, review build.py')
    edits = []
    for m in hits:
        line = text[text.rfind('\n', 0, m.start()) + 1:m.start()]
        if re.fullmatch(r'\s*SOU\s*=\s*\{\s*', line):
            edits.append((m.start(), m.end(), f'OR = {{ {m.group(0)} {own} }}'))
        else:
            edits.append((m.end(), m.end(), f' {own}'))
    return apply_edits(text, edits)


def patch_norway_focus(text, ver):
    return VANILLA_HEADER.format(ver=ver) + anti_stalinist(text, 'norway.txt', 'SOV_the_left_opposition', 4)


def patch_norway_scripted_loc(text, ver):
    return VANILLA_HEADER.format(ver=ver) + anti_stalinist(text, 'AAT_Norway_scripted_loc.txt', 'SOV_the_left_opposition', 2)


def patch_poland_focus(text, ver):
    return VANILLA_HEADER.format(ver=ver) + anti_stalinist(text, 'poland.txt', 'SOV_the_left_opposition', 1)


# ---------------------------------------------------------------- the Spanish tree (the author, 21 December 2026)
def patch_spain_focus(text, ver):
    """A republican Spain that accepted our "Invitation to Integration" (pussr.850) does not leave the Soviet Union:
    "Subvert Soviet Control" and "War of Independence" are bypassed (the vanilla bypass of both is empty). The two
    focuses that the bypass would open and that vanilla means to close to a Soviet puppet - the pact with Germany and
    Italy and "Deal with the Devil" - name the tag SOU, the vanilla alias of the Soviet Union: written as SOV here,
    so that they stay closed. The POUM gets no war goal against our anti-Stalinist Soviet Union (24 December). Every
    place must be found exactly the given number of times, or the build stops (the game changed the file)."""
    nodes = scan_blocks(text)
    tree, blocks = focus_blocks(text, nodes)
    eol = '\r\n' if '\r\n' in text else '\n'
    edits = []

    def inner(fid, key):
        if fid not in blocks:
            raise SystemExit(f'spain.txt: no focus {fid} - review build.py')
        found = [x for x in children(nodes, blocks[fid]) if x[0] == key]
        if len(found) != 1:
            raise SystemExit(f'spain.txt: {fid} has {len(found)} blocks {key} - review build.py')
        return found[0]

    for fid in ('SPR_subvert_soviet_control', 'SPR_war_of_independence'):
        _, _, o, c, _ = inner(fid, 'bypass')
        if text[o + 1:c].strip():
            raise SystemExit(f'spain.txt: the bypass of {fid} is not empty - vanilla changed, review build.py')
        edits.append((o + 1, c, f' # PUSSR: the Soviet invitation was accepted{eol}'
                                f'\t\t\tcustom_trigger_tooltip = {{{eol}'
                                f'\t\t\t\ttooltip = PUSSR_ci_spain_integrated_tt{eol}'
                                f'\t\t\t\tPUSSR_ci_integrated_trigger = yes{eol}'
                                f'\t\t\t}}{eol}\t\t'))
    for fid in ('SPR_enemies_of_our_enemy', 'SPR_deal_with_the_devil'):
        _, _, o, c, _ = inner(fid, 'available')
        hits = list(re.finditer(r'is_subject_of\s*=\s*SOU\b', text[o:c]))
        if len(hits) != 1:
            raise SystemExit(f'spain.txt: {fid} names SOU {len(hits)} times - vanilla changed, review build.py')
        edits.append((o + hits[0].start(), o + hits[0].end(), 'is_subject_of = SOV'))
    text = apply_edits(text, edits)
    return VANILLA_HEADER.format(ver=ver) + anti_stalinist(text, 'spain.txt', 'SOV_the_right_opposition', 2)


def patch_spain_events(text, ver):
    """lar_spain.83 offers the Soviet Union to seize Spanish states while "Subvert Soviet Control" is worked on. The
    game counts a bypassed focus as worked on (run ZZA, 21 December 2026), so the event does not look at a Spain that
    accepted our invitation."""
    nodes = scan_blocks(text)
    found = [x for x in nodes if x[0] == 'country_event' and x[4] == 0
             and re.search(r'(?m)^\s*id\s*=\s*lar_spain\.83\b', text[x[2]:x[3]])]
    if len(found) != 1:
        raise SystemExit(f'LAR_Spain.txt: lar_spain.83 found {len(found)} times - vanilla changed, review build.py')
    _, _, o, c, _ = found[0]
    hits = list(re.finditer(r'(?m)^([ \t]*)original_tag_to_check\s*=\s*SPR\b[^\r\n]*', text[o:c]))
    if len(hits) != 1:
        raise SystemExit(f'LAR_Spain.txt: the condition of lar_spain.83 found {len(hits)} times - review build.py')
    eol = '\r\n' if '\r\n' in text else '\n'
    at = o + hits[0].end()
    line = f'{eol}{hits[0].group(1)}NOT = {{ has_country_flag = PUSSR_ci_integrated }} # PUSSR: the invitation was accepted'
    return VANILLA_HEADER.format(ver=ver) + apply_edits(text, [(at, at, line)])


def patch_goe_on_actions(text, ver):
    """India freed from Britain without four focuses gets "The Partition of India" (GOE_RAJ_partition.6), which puts a
    democracy in power and splits the country. A communist India stays whole and communist (the author, 30 December
    2026): the event is not sent to it. PUSSR_ci_kg_red - our own step of autonomy, the government is restored after it
    (PUSSR_ci_keep_government_restore_effect)."""
    found = [x for x in scan_blocks(text) if x[0] == 'on_subject_free' and 'GOE_RAJ_partition.6' in text[x[2]:x[3]]]
    if len(found) != 1:
        raise SystemExit(f'13_goe_on_actions.txt: the partition of India found {len(found)} times - review build.py')
    _, _, o, c, _ = found[0]
    hits = list(re.finditer(r'(?m)^([ \t]*)has_completed_focus\s*=\s*RAJ_his_majestys_loyal_government\b[^\r\n]*',
                            text[o:c]))
    if len(hits) != 1:
        raise SystemExit(f'13_goe_on_actions.txt: the focuses of the partition found {len(hits)} times - review build.py')
    eol = '\r\n' if '\r\n' in text else '\n'
    at = o + hits[0].end()
    ind = hits[0].group(1)
    lines = (f'{eol}{ind}has_government = communism # PUSSR: a communist India is not split'
             f'{eol}{ind}has_country_flag = PUSSR_ci_kg_red # PUSSR')
    return VANILLA_HEADER.format(ver=ver) + apply_edits(text, [(at, at, lines)])


def patch_lar_occupation(text, ver):
    """occupied_countries.2 (the uprising of an occupied people) gives the new government a random ideology and never
    touches the government of a country that exists and fights the occupier. Where we acted among the people - the
    weapons wait for the uprising, or our push or a running preparation is on a state the occupier holds - the
    government is communist, also the one of a government in exile, capitulated or without states (the author,
    24 December 2026). A country that still fights on its own land keeps its government."""
    nodes = scan_blocks(text)
    found = [x for x in nodes if x[0] == 'country_event' and x[4] == 0
             and re.search(r'(?m)^\s*id\s*=\s*occupied_countries\.2\b', text[x[2]:x[3]])]
    if len(found) != 1:
        raise SystemExit(f'LAR_occupation.txt: occupied_countries.2 found {len(found)} times - review build.py')
    _, _, o, c, _ = found[0]
    eol = '\r\n' if '\r\n' in text else '\n'

    def anchor(pattern):
        hits = list(re.finditer(pattern, text[o:c]))
        if len(hits) != 1:
            raise SystemExit(f'LAR_occupation.txt: {pattern!r} found {len(hits)} times - vanilla changed')
        return o + hits[0].start(), o + hits[0].end(), hits[0].group(1)

    def block(indent, lines):
        return ''.join(f'{indent}{line}{eol}' for line in lines)

    edits = []
    at, _, ind = anchor(r'(?m)^([ \t]*)# change ideology if necessary')
    edits.append((at, at, block(ind, [
        '# PUSSR: did we act among the people that rises?',
        'set_temp_variable = { pussr_ours = 0 }',
        'if = {',
        '\tlimit = {',
        '\t\tNOT = { original_tag = SOV }',
        '\t\tcheck_variable = { civil_war_country_picked = 0 }',
        '\t\tOR = {',
        '\t\t\tvar:occupied_country = { check_variable = { PUSSR_ci_arms > 0 } }',
        '\t\t\tany_controlled_state = {',
        '\t\t\t\toccupied_country_tag = occupied_country',
        '\t\t\t\tOR = {',
        '\t\t\t\t\thas_state_flag = PUSSR_ci_rm_push',
        '\t\t\t\t\thas_state_flag = PUSSR_ci_rm_run_support',
        '\t\t\t\t\thas_state_flag = PUSSR_ci_rm_run_arms',
        '\t\t\t\t}',
        '\t\t\t}',
        '\t\t}',
        '\t}',
        '\tset_temp_variable = { pussr_ours = 1 }',
        '}',
    ]) ))
    _, end, ind = anchor(r'(?m)^([ \t]*)NOT = \{ tag = new_occupied_country \}')
    edits.append((end, end, eol + eol.join(ind + line for line in [
        'AND = { # PUSSR: our uprising replaces a government that has left its land',
        '\tcheck_variable = { pussr_ours = 1 }',
        '\thas_civil_war = no',
        '\tOR = {',
        '\t\tis_government_in_exile = yes',
        '\t\thas_capitulated = yes',
        '\t\tnum_of_controlled_states < 1',
        '\t}',
        '}',
    ])))
    at, _, ind = anchor(r'(?m)^([ \t]*)# change government if necesarry')
    edits.append((at, at, block(ind, [
        '# PUSSR: the government of our uprising is communist',
        'if = {',
        '\tlimit = { check_variable = { pussr_ours = 1 } }',
        '\tset_temp_variable = { allowed_party_neutrality = 0 }',
        '\tset_temp_variable = { allowed_party_democratic = 0 }',
        '\tset_temp_variable = { allowed_party_fascism = 0 }',
        '\tset_temp_variable = { allowed_party_communism = 1 }',
        '}',
    ])))
    at, _, ind = anchor(r'(?m)^([ \t]*)# create war if necesarry')
    edits.append((at, at, block(ind, [
        '# PUSSR: the report of our uprising, once for a people (the variable stays also while there is no country)',
        'if = {',
        '\tlimit = {',
        '\t\tcheck_variable = { pussr_ours = 1 }',
        '\t\tvar:occupied_country = { NOT = { check_variable = { PUSSR_atm_uprising = 1 } } }',
        '\t}',
        '\tvar:occupied_country = { set_variable = { PUSSR_atm_uprising = 1 } }',
        '\tvar:new_occupied_country = { country_event = { id = pussr.898 days = 1 } }',
        '}',
    ])))
    return VANILLA_HEADER.format(ver=ver) + apply_edits(text, edits)


# ---------------------------------------------------------------- our own focus tree
def gen_focus_tree(focus_src, vanilla_text):
    """OUR_TREE_FILE: the root as a shared focus (the vanilla tree shows it too) and the tree of our branches.

    In our tree the root stands to the right of the window of continuous focuses; in the vanilla tree it stands
    in the place of the exile branch."""
    nodes = scan_blocks(focus_src)
    tops = [x for x in nodes if x[4] == 0]
    if any(x[0] != 'focus' for x in tops):
        raise SystemExit('PUSSR_focuses*.txt: only "focus = { }" blocks are expected')
    root = [x for x in tops if re.search(r'(?m)^\s*id\s*=\s*%s\b' % OUR_ROOT, focus_src[x[2]:x[3]])]
    if len(root) != 1 or focus_src[root[0][2]:root[0][3]].count(ROOT_X_MARK) != 1:
        raise SystemExit(f'PUSSR_focuses*.txt: one root {OUR_ROOT} with exactly one "{ROOT_X_MARK}" is expected')
    start, end = root[0][1], root[0][3] + 1

    rel, _ = layout('focus_tree = {\n' + focus_src + '\n}', set())  # the root at (0, 0)
    first_col = -(-(CONT_POS[0] + CONT_SIZE[0]) // CELL[0])  # the first column right of the window
    last_row = (CONT_POS[1] + CONT_SIZE[1] - 1) // CELL[1]
    beside = [x for x, y in rel.values() if y <= last_row]
    tree_x = max(first_col - min(beside), -min(x for x, y in rel.values()))
    vanilla_x, vanilla_y = layout(vanilla_text, set())[0][EXILE_ROOT]

    block = focus_src[start:end].replace('focus', 'shared_focus', 1).replace(
        ROOT_X_MARK,
        f'x = {tree_x} # computed by build.py: right of the window of continuous focuses\n'
        f'\t\toffset = {{ # in the vanilla tree: the place of the vanilla exile branch\n'
        f'\t\t\tx = {vanilla_x - tree_x}\n\t\t\ty = {vanilla_y}\n'
        f'\t\t\ttrigger = {{ has_focus_tree = soviet_focus }}\n\t\t}}')
    body = (focus_src[:start].rstrip(' \t') + focus_src[end:]).strip('\n').rstrip()
    out = (TREE_HEADER + '\n' + block + '\n\n'
           'focus_tree = {\n'
           f'\tid = {OUR_TREE}\n\n'
           '\tcountry = {\n\t\tfactor = 0 # never picked by the game: our root loads it\n\t}\n'
           '\tdefault = no\n\n'
           f'\tcontinuous_focus_position = {{ x = {CONT_POS[0]} y = {CONT_POS[1]} }}\n'
           f'\tinitial_show_position = {{ focus = {OUR_ROOT} }}\n\n'
           + ''.join(f'\tshared_focus = {fid} # vanilla, hidden here: listed so that it stays completed\n'
                     for fid in free_focus_set(vanilla_text)[1])
           + f'\tshared_focus = {OUR_ROOT}\n\n'
           + body + '\n}\n')
    return out, tree_x


# ---------------------------------------------------------------- scripted effects hooks
def patch_scripted_effects(text, ver):
    nodes = scan_blocks(text)
    top = {x[0]: x for x in nodes if x[4] == 0}
    edits = []
    for vanilla, ours in EFFECT_HOOKS.items():
        if vanilla not in top:
            raise SystemExit(f'SOV_scripted_effects.txt: {vanilla} not found - vanilla changed?')
        at = top[vanilla][2] + 1
        edits.append((at, at,
                      f'\n\tIF = {{ limit = {{ PUSSR_is_collective_opposition = yes }} {ours} = yes }} # PUSSR hook'))
    # the start step of the Home of the Revolution stands for the vanilla one (see patch_history): the opposition loses it as well
    old = '\tSOV = { remove_ideas = home_of_revolution }'
    if text.count(old) != 1:
        raise SystemExit('SOV_scripted_effects.txt: SOV = { remove_ideas = home_of_revolution } not found exactly once - vanilla changed?')
    at = text.index(old) + len(old)
    edits.append((at, at, '\n\tSOV = { if = { limit = { has_idea = PUSSR_home_of_revolution_start } remove_ideas = PUSSR_home_of_revolution_start } } # PUSSR'))
    return VANILLA_HEADER.format(ver=ver) + apply_edits(text, edits)


# ---------------------------------------------------------------- history
# The vanilla block "1939.1.1" of the Soviet Union is Stalin's world: his purges, his Beria, his laws, his focuses. On
# the path of the hero none of it happened, so the scenario of 1939 takes the whole of it out and puts the state of
# the author's save in its place (src/PUSSR_start.py; the effect PUSSR_start_1939_sov_effect). What stays: the pact
# with Germany and the claims, the technologies, the doctrines, the divisions, the ships, the special projects, the
# variants. Every part below must be found exactly once, or the build stops (the game changed the block).
CUT_1939 = (
    # (what it is, first line (included), last line (included) or None for the first line alone)
    ('1198 political power', '\tadd_political_power = 1198\n', None),
    ('stability and war support (the start effect sets the values of the save)', '\tset_stability = 0.75\n', '\tset_war_support = 0.55 #Needs at least 0.5 to make sense with War Economy Law\n'),
    ('designers and laws', '\t#DESIGNERS AND LAWS\n', '\t\textensive_conscription\n\t}\n'),
    ('purges, Beriya, the paranoia, the cowed generals', '\t###################\n\t### Purge stuff ###', '\t\tadd_to_temp_variable = { navy_leader_counter = 1 }\n\t}\n'),
    ('the focuses of 1936-1939', '\t#1936\n\tcomplete_national_focus = SOV_heavy_industry', '\tcomplete_national_focus = SOV_baltic_security #35 -> 1939\n'),
    ('the plans and the politburo', '\t#FYP NS\n', '\tadd_dynamic_modifier = { modifier = SOV_the_politburo_good_dynamic_modifier }\n'),
    ('the fake idea of the plan of 1939', '\tadd_ideas = SOV_second_five_year_plan_fake_1939_ns\n', None),
)


# The leader of the Soviet Union on the screen of the choice of a country of 1939 (the author, 13 December: the portrait and the
# name of Alla Pervomayskaya). The screen reads the leader from the history, not from the state after on_startup, and a bookmark
# has no field for the name, so the history of 1939 makes the character of the screen the leader; the start effect retires her
# the moment the hero takes power (gen_start_effects). The way vanilla changes a leader by 1939 (ENG - Britain.txt, GER - Germany.txt).
SCREEN_LEADER_1939 = (
    '\t# PUSSR: start of 1939 - the leader of the screen of the choice of a country (the start effect retires her)\n'
    f'\trecruit_character = {ST.SCREEN_1939_PORTRAIT}\n'
    '\tadd_country_leader_role = {\n'
    f'\t\tcharacter = {ST.SCREEN_1939_PORTRAIT}\n'
    '\t\tpromote_leader = yes\n'
    '\t\tcountry_leader = {\n\t\t\tideology = marxism\n\t\t\texpire = "1999.1.1.1"\n\t\t}\n'
    '\t}\n')


def cut_stalin_1939(text):
    for what, first_line, last_line in CUT_1939:
        i = text.find(first_line)
        if i < 0 or text.count(first_line) != 1:
            raise SystemExit(f'SOV history: "{what}" ({first_line.strip()[:40]}) found {text.count(first_line)} times - vanilla changed?')
        j = i + len(first_line)
        if last_line is not None:
            k = text.find(last_line, i)
            if k < 0:
                raise SystemExit(f'SOV history: the end of "{what}" not found - vanilla changed?')
            j = k + len(last_line)
        text = text[:i] + (f'\t# PUSSR: start of 1939 - cut: {what}\n' if what.startswith(('purges', 'the focuses', 'the plans', 'designers')) else '') + text[j:]
    mark = '\t# PUSSR: start of 1939 - cut: purges, Beriya, the paranoia, the cowed generals\n'
    if text.count(mark) != 1:
        raise SystemExit('SOV history: the mark of the cut purges not found once')
    return text.replace(mark, mark + SCREEN_LEADER_1939)


def strip_oob_production(text, ver):
    """The three files of the order of battle of the Soviet Union of 1939 that this mod's history loads (the land one with "No Step
    Back", the air one with "By Blood Alone", the naval one with "Man the Guns"): the starting production (instant_effect, only
    add_equipment_production inside) is cut out - the author's production lines are set by the start effect (the game has no effect that
    takes a line away, so vanilla lines cannot be left in). Nothing else in the file changes. Not found as expected - the build stops."""
    key = 'instant_effect = {'
    if text.count(key) != 1:
        raise SystemExit(f'history/units: instant_effect found {text.count(key)} times, once expected - vanilla changed?')
    i = text.find(key)
    j, depth = i + len(key), 1
    while depth:
        depth += (text[j] == '{') - (text[j] == '}')
        j += 1
    body = re.sub(r'#[^\n]*', '', text[i + len(key):j - 1])
    pos = 0
    while True:   # every block of the body is one add_equipment_production
        k = body.find('add_equipment_production = {', pos)
        if k < 0:
            break
        e, d = k + len('add_equipment_production = {'), 1
        while d:
            d += (body[e] == '{') - (body[e] == '}')
            e += 1
        body = body[:k] + body[e:]
    if body.strip():
        raise SystemExit('history/units: instant_effect holds more than the production lines - vanilla changed?')
    return (VANILLA_HEADER.format(ver=ver) + text[:i]
            + '# PUSSR: the starting production is set by the start effect (PUSSR_start_1939_sov_effect), the vanilla lines are cut out\n'
            + text[j:])


def patch_history(text, ver):
    """Recruit the hero at game start (vanilla SOV_supreme_soviet pattern); his advisor role lives in
    common/characters/PUSSR_characters.txt and only becomes available after our root focus."""
    anchor = re.search(r'(?m)^recruit_character = SOV_supreme_soviet[^\n]*\n', text)
    if not anchor:
        raise SystemExit('history anchor "recruit_character = SOV_supreme_soviet" not found - vanilla changed?')
    paranoia = re.search(r'(?m)^country_event = \{ id = NSB_soviet_paranoia_system_events\.01[^\n]*\n', text)
    if not paranoia or paranoia.start() < anchor.end():
        raise SystemExit('history: the vanilla start of the paranoia not found after the anchor - vanilla changed?')
    # the vanilla start (day 90-100) is replaced by ours: pussr.31 on day 71 on every path (with our root or
    # without it), only while Stalin rules (the author, 11 December). The vanilla focuses of Stalin's path still
    # call the event themselves.
    text = (text[:paranoia.start()]
            + '# PUSSR: the vanilla start of the paranoia (day 90-100) is replaced by pussr.31 on day 71\n'
            + 'country_event = { id = pussr.31 days = 70 }\n'
            + text[paranoia.end():])
    line = ('recruit_character = SOV_PUSSR_traveller # PUSSR\n'
            '# PUSSR: the vanilla random purges must never pick him (he has his own event, pussr.1)\n'
            'SOV_PUSSR_traveller = { set_character_flag = SOV_safe_from_purge_flag }\n'
            '# PUSSR: science direction: only the USSR may build the experimental complex of Socio-Economic\n'
            '# Development; the new scientist of the area\n'
            f'set_technology = {{ {SOCIO_FACILITY_TECH} = 1 }}\n'
            f'recruit_character = {LEBEDEV} # PUSSR\n'
            '# PUSSR: the scientists of land warfare and of naval projects (design documents, 10 December)\n'
            f'recruit_character = {BARYKOV} # PUSSR\n'
            f'recruit_character = {KRYLOV} # PUSSR\n')
    text = cut_stalin_1939(text)
    # The spirit the game starts with: the vanilla key home_of_revolution has a sprite of its own (GFX_idea_home_of_revolution); the
    # game takes the picture from it and ignores the line `picture` of our SOV.txt (the author saw the vanilla icon in a new game of
    # 1936, 17 December 2026). The history gives our copy of the idea instead (common/ideas/PUSSR_ideas.txt): the same effect, the
    # same name and text, our picture.
    old = '\thome_of_revolution\n'
    if text.count(old) != 1:
        raise SystemExit('SOV history: home_of_revolution in add_ideas not found exactly once - vanilla changed?')
    text = text.replace(old, '\tPUSSR_home_of_revolution_start # PUSSR\n')
    # the four operatives of the vanilla history are made in the scenarios before 1939 only: the scenario of 1939 makes the
    # operatives of the save (the start effect, 8b)
    at = text.find('name = SOV_alexander_rado')
    dlc = text.rfind('has_dlc = "La Resistance"', 0, at)
    if text.count('name = SOV_alexander_rado') != 1 or dlc < 0 or at - dlc > 200:
        raise SystemExit('SOV history: the block of the operatives not found as expected - vanilla changed?')
    mark = 'has_dlc = "La Resistance"'
    text = text[:dlc + len(mark)] + '\n\t\thas_start_date < 1939.1.1 # PUSSR: the scenario of 1939 has the operatives of the save' + text[dlc + len(mark):]
    # the last block of the file: what the player must see at the first frame (technologies, buildings, the complex of Leningrad, the project
    # "Park", the agency, the elections of the screen) - PUSSR_start_1939_history_effect, gen_start_history_effect. It stands after every
    # other block of the date, vanilla does the same (FIN - Finland.txt:632 has a second block 1939.1.1 after the plain set_politics)
    text = (text.rstrip('\n') + '\n\n# PUSSR: start of 1939 - the state of the save that the player sees at the first frame (the effect is generated:\n'
            '# common/scripted_effects/PUSSR_start_generated_effects.txt)\n1939.1.1 = {\n\tPUSSR_start_1939_history_effect = yes\n}\n')
    return VANILLA_HEADER.format(ver=ver) + text[:anchor.end()] + line + text[anchor.end():]


# ---------------------------------------------------------------- economy direction
# vanilla focus -> our focus that counts as it (our tree hides the vanilla ones)
FIVE_YEAR_PLAN_FINISHED = ('SOV_finish_the_five_year_plan', 'PUSSR_socialist_development_plan')
KAGANOVICH = 'SOV_lazar_kaganovich'  # vanilla hires him after "Finish the Five Year Plan"
# Zhukov (a theorist of the doctrine) is available after "Positive Heroism"; on our path, after focus 63 (the author,
# 6 December: "opens Zhukov as an expert")
ZHUKOV = 'SOV_georgy_zhukov'
KHRUSHCHEV = 'SOV_nikita_khrushchyov'  # a candidate of the fourth repeated elections (the author, 26 December)
POSITIVE_HEROISM = ('SOV_positive_heroism', 'PUSSR_new_army_doctrine')
# Rokossovsky (an adviser of the high command) is available after the same vanilla focus; on our path, after focus 66
# "Combined Arms" (the author, 6 December)
ROKOSSOVSKY = 'SOV_konstantin_rokossovsky'
POSITIVE_HEROISM_ROKOSSOVSKY = ('SOV_positive_heroism', 'PUSSR_combined_arms')
# diplomacy direction (7 December): focus 112 "Bet on Strategic Security" opens Molotov and Litvinov as advisors
MOLOTOV = 'SOV_vyacheslav_molotov'
INDIVIDUAL_SECURITY = ('SOV_policy_of_individual_security', 'PUSSR_strategic_security')
LITVINOV = 'SOV_maksim_litvinov'
COLLECTIVE_SECURITY = ('SOV_policy_of_collective_security', 'PUSSR_strategic_security')
NATIONAL_ACADEMIES = ('SOV_national_academies_of_sciences', 'PUSSR_national_academies')
FOREIGN_EXPERTS = ('SOV_foreign_experts', 'PUSSR_reorganise_gosplan')
RAILWAYS = ('SOV_improve_railway_network', 'PUSSR_modernise_railways')

# ---------------------------------------------------------------- science direction
SOCIO_SPEC = 'PUSSR_specialization_socioeconomic'  # common/special_projects/specialization
SOCIO_FACILITY_TECH = 'PUSSR_socioeconomic_facility_tech'  # only the USSR gets it: the experimental complex
LEBEDEV = 'SOV_PUSSR_sergey_lebedev'  # common/characters/PUSSR_science_characters.txt
BARYKOV = 'SOV_PUSSR_nikolay_barykov'  # common/characters/PUSSR_army_characters.txt
KRYLOV = 'SOV_PUSSR_alexey_krylov'  # common/characters/PUSSR_navy_characters.txt
IOFFE = 'SOV_abram_ioffe'  # vanilla scientist; in our area level 2 and "Genius" (design, 4 December)
IOFFE_LEVEL, IOFFE_TRAIT = 2, 'scientist_trait_genius'
# vanilla file -> (research tab, its technologies in vanilla, of them with a list of areas already, of those with
# two areas); a game update that changes these numbers stops the build. Only the tab "Industry" (the author,
# 18 December 2026): the tab "Electronics" stays vanilla
SOCIO_TECHS = {
    'industry.txt': ('industry_folder', 43, 0, 0),
}


def patch_technologies(text, ver, name):
    """Research in the tab "Industry" gives breakthrough progress to our area too (design: general principles of
    4 December, p. 4; since 18 December not the tab "Electronics"), in the vanilla way:
    special_project_specialization. A technology takes two areas at most ("Technology has more than two
    specializations", scenario M): those that give two vanilla ones stay as they are."""
    folder, expected, listed, full = SOCIO_TECHS[name]
    nodes = scan_blocks(text)
    edits = []
    found = with_list = with_two = 0
    for tech in (n for n in nodes if n[4] == 1):
        inside = [n for n in nodes if n[4] == 2 and tech[2] < n[2] < tech[3]]
        if not any(n[0] == 'folder' and re.search(r'(?m)^[^#\n]*\bname\s*=\s*%s\b' % folder, text[n[2]:n[3]])
                   for n in inside):
            continue
        found += 1
        spec = [n for n in inside if n[0] == 'special_project_specialization']
        if len(spec) > 1:
            raise SystemExit(f'technologies/{name}: {tech[0]}: two lists of areas - vanilla changed?')
        if spec:
            with_list += 1
            areas = re.sub(r'#[^\n]*', '', text[spec[0][2] + 1:spec[0][3]]).split()
            if len(areas) >= 2:
                with_two += 1
            else:
                edits.append((spec[0][3], spec[0][3], f' {SOCIO_SPEC} '))
        else:
            edits.append((tech[3], tech[3], f'\tspecial_project_specialization = {{ {SOCIO_SPEC} }} # PUSSR\n\t'))
    if (found, with_list, with_two) != (expected, listed, full):
        raise SystemExit(f'technologies/{name}: {found} technologies of {folder}, {with_list} with a list of areas, '
                         f'{with_two} with two; expected {expected}, {listed}, {full} - vanilla changed, review '
                         f'build.py')
    return VANILLA_HEADER.format(ver=ver) + apply_edits(text, edits)


def patch_ioffe(text, nodes):
    """Edits of Abram Ioffe: our area and the trait "Genius" next to the nuclear ones of vanilla."""
    char = [n for n in nodes if n[0] == IOFFE and n[4] == 1]
    role = [n for n in nodes if n[0] == 'scientist' and n[4] == 2 and char and char[0][2] < n[2] < char[0][3]]
    traits = [n for n in nodes if n[0] == 'traits' and n[4] == 3 and role and role[0][2] < n[2] < role[0][3]]
    skills = [n for n in nodes if n[0] == 'skills' and n[4] == 3 and role and role[0][2] < n[2] < role[0][3]]
    if (len(char), len(role), len(traits), len(skills)) != (1, 1, 1, 1) or IOFFE_TRAIT in text[traits[0][2]:traits[0][3]]:
        raise SystemExit(f'characters/SOV.txt: the scientist role of {IOFFE} not as expected - vanilla changed?')
    return [(traits[0][3], traits[0][3], f'{IOFFE_TRAIT} '),
            (skills[0][3], skills[0][3], f'\t{SOCIO_SPEC} = {IOFFE_LEVEL} # PUSSR\n\t\t\t')]


def patch_state_view_gfx(text, ver):
    """The strip of building icons: ours is the vanilla one with five more frames (32-36, our buildings of the
    science direction; _dev/make_icons.py)."""
    block = re.search(r'spriteType = \{\s*name = "GFX_buildings_strip".*?\}', text, re.S)
    if not block:
        raise SystemExit('countrystateview.gfx: GFX_buildings_strip not found - vanilla changed?')
    new = block.group(0)
    for old, repl in (('textureFile = "gfx/interface/buildings/building_icon_strip.dds"',
                       'textureFile = "gfx/interface/buildings/PUSSR_building_icon_strip.dds" # PUSSR'),
                      ('noOfFrames = 31', 'noOfFrames = 36 # PUSSR: vanilla 31')):
        if new.count(old) != 1:
            raise SystemExit(f'countrystateview.gfx: "{old}" of GFX_buildings_strip not found - vanilla changed: '
                             f'check the frame numbers of PUSSR_science_buildings.txt and make_icons.py')
        new = new.replace(old, repl)
    return ('# GENERATED by progressive_ussr/_dev/build.py from vanilla HOI4 %s - do not edit by hand\n' % ver
            + text[:block.start()] + new + text[block.end():])


def patch_menubar_gfx(text, ver):
    """The button of achievements of the top bar in a game shows the author's star (11 December, G-165;
    make_icons.py). The vanilla shader greys a disabled button - with a mod it is disabled - so ours is the vanilla
    one that does not (gfx/FX/buttonstate_nodownordisableeffect.shader). Nothing else changes."""
    block = list(re.finditer(r'spriteType = \{\s*name = "GFX_achievements_button"[^}]*\}', text))
    if len(block) != 1:
        raise SystemExit(f'menubar.gfx: GFX_achievements_button found {len(block)} times - vanilla changed?')
    new = block[0].group(0)
    for old, repl in (('texturefile = "gfx//interface//topbar//achievements_button.dds"',
                       'texturefile = "gfx/interface/topbar/PUSSR_achievements_button.dds" # PUSSR'),
                      ('effectFile = "gfx/FX/buttonstate.lua"',
                       'effectFile = "gfx/FX/buttonstate_nodownordisableeffect.lua" # PUSSR')):
        if new.count(old) != 1:
            raise SystemExit(f'menubar.gfx: "{old}" of GFX_achievements_button not found - vanilla changed?')
        new = new.replace(old, repl)
    return ('# GENERATED by progressive_ussr/_dev/build.py from vanilla HOI4 %s - do not edit by hand\n' % ver
            + text[:block[0].start()] + new + text[block[0].end():])


FRONTEND_BG = 'gfx/loadingscreens/load_PUSSR_union'  # the first of PUSSR_art.LOADING_SCREENS


def patch_frontend_bg(text, ver, names):
    """The picture behind the main menu before the manager of backgrounds puts its own (and when the settings of the
    player name none of ours) is ours instead of the vanilla load_5 (the author, 15 December 2026: only our loading
    screens). Nothing else changes."""
    for name in names:
        old = f'"gfx/loadingscreens/{name}.dds"'
        if text.count(old) != 1:
            raise SystemExit(f'frontendmainviewbg*.gfx: {old} found {text.count(old)} times - vanilla changed?')
        text = text.replace(old, f'"{FRONTEND_BG}{name[len("load_5"):]}.dds" # PUSSR')
    return GUI_HEADER % ver + text


def gen_backgrounds():
    """Only the loading screens of the mod (PUSSR_art.LOADING_SCREENS): common/frontend/backgrounds/base_backgrounds.txt
    stands in the place of the vanilla list, so none of the vanilla pictures (the DLC ones are in it too) is offered;
    the sprites of the small pictures of the list "change background", as the vanilla DLC backgrounds have them."""
    head = OWN_HEADER.replace('_dev/src/PUSSR_zones.py', '_dev/src/PUSSR_art.py (LOADING_SCREENS)')
    names = [f'load_PUSSR_{name}' for _, name in ART.LOADING_SCREENS]
    listed = head + ('# The vanilla file of this name is replaced: only our pictures (the author, 15 December 2026).\n'
                     '# No dlc_allowed: every player sees them.\n') + ''.join(f'{n} = {{}}\n' for n in names)
    sprites = head + 'spriteTypes = {\n' + ''.join(
        f'\tcorneredTileSpriteType = {{\n\t\tname = "GFX_{n}_small"\n'
        f'\t\ttexturefile = "gfx/loadingscreens/{n}_small.dds"\n'
        '\t\tborderSize = { x=0 y=0 }\n\t\tsize = { x=192 y=144 }\n'
        '\t\ttilingCenter = no\n\t\teffectFile = "gfx/FX/buttonstate.shader"\n\t}\n' for n in names) + '}\n'
    return {'common/frontend/backgrounds/base_backgrounds.txt': listed, 'interface/PUSSR_backgrounds.gfx': sprites}


# ---------------------------------------------------------------- advisors from exile
EXILE_FOCUS = 'PUSSR_civilian_control_of_nkvd'
EXILE_ADVISORS = [  # the groups of PUSSR_scripted_triggers.txt and Trotsky
    'SOV_grigory_zinovyev', 'SOV_lev_kamenev', 'SOV_ivan_smirnov', 'SOV_grigory_sokolnikov',
    'SOV_aleksandr_shlyapnikov', 'SOV_karl_radek', 'SOV_ivar_smilga', 'SOV_yevgeny_preobrazhensky',
    'SOV_martemyan_ryutin', 'SOV_nikolay_ustryalov', 'SOV_nikolay_bukharin', 'SOV_aleksey_rykov',
    'SOV_mikhail_tomsky', 'SOV_lev_trotsky',
]  # not Litvinov (the author, 3 December): not tied to focus 12; since 7 December our focus 112 opens him (and Molotov)


def no_advisor_while_ruling(char, where):
    """The character may win the Politburo elections (pussr.20): while he rules, nobody hires him as an advisor."""
    new, n = re.subn(r'(\badvisor = \{.*?\bavailable = \{)', r'\1\n\t\t\t\tis_country_leader = no # PUSSR', char,
                     flags=re.S)
    if n != 1:
        raise SystemExit(f'{where}: {n} advisor conditions, expected 1 - vanilla changed?')
    return new


def patch_characters(text, ver):
    """Vanilla ties these advisors to focuses of the vanilla oppositions. After our focus 12 those conditions
    no longer apply; before it, and on every other path, the vanilla ones stay."""
    nodes = scan_blocks(text)
    edits = []
    for who in EXILE_ADVISORS:
        char = [n for n in nodes if n[0] == who and n[4] == 1]
        found = []
        for c in char:
            for adv in (n for n in nodes if n[0] == 'advisor' and n[4] == 2 and c[2] < n[1] < c[3]):
                if re.search(r'slot\s*=\s*political_advisor', text[adv[2]:adv[3]]):
                    found += [n for n in nodes if n[0] == 'available' and n[4] == 3 and adv[2] < n[1] < adv[3]]
        if len(found) != 1:
            raise SystemExit(f'characters/SOV.txt: {who}: {len(found)} political advisor conditions, expected 1 - vanilla changed?')
        o, c = found[0][2] + 1, found[0][3]
        edits.append((o, o, f'\n\t\t\t\tif = {{ # PUSSR\n\t\t\t\t\tlimit = {{ NOT = {{ has_completed_focus = {EXILE_FOCUS} }} }}'))
        edits.append((c, c, '\t}\n\t\t\t\tis_country_leader = no # PUSSR\n\t\t\t'))
    char = [n for n in nodes if n[0] == KAGANOVICH and n[4] == 1]
    if len(char) != 1:
        raise SystemExit(f'characters/SOV.txt: {KAGANOVICH} found {len(char)} times - vanilla changed?')
    o, c = char[0][2], char[0][3]
    edits.append((o, c, our_focus_or(text[o:c], FIVE_YEAR_PLAN_FINISHED, 1, f'characters/SOV.txt: {KAGANOVICH}')))
    char = [n for n in nodes if n[0] == ZHUKOV and n[4] == 1]
    if len(char) != 1:
        raise SystemExit(f'characters/SOV.txt: {ZHUKOV} found {len(char)} times - vanilla changed?')
    o, c = char[0][2], char[0][3]
    edits.append((o, c, no_advisor_while_ruling(
        our_focus_or(text[o:c], POSITIVE_HEROISM, 1, f'characters/SOV.txt: {ZHUKOV}'), f'characters/SOV.txt: {ZHUKOV}')))
    char = [n for n in nodes if n[0] == ROKOSSOVSKY and n[4] == 1]
    if len(char) != 1:
        raise SystemExit(f'characters/SOV.txt: {ROKOSSOVSKY} found {len(char)} times - vanilla changed?')
    o, c = char[0][2], char[0][3]
    edits.append((o, c, no_advisor_while_ruling(
        our_focus_or(text[o:c], POSITIVE_HEROISM_ROKOSSOVSKY, 1, f'characters/SOV.txt: {ROKOSSOVSKY}'),
        f'characters/SOV.txt: {ROKOSSOVSKY}')))
    char = [n for n in nodes if n[0] == KHRUSHCHEV and n[4] == 1]
    if len(char) != 1:
        raise SystemExit(f'characters/SOV.txt: {KHRUSHCHEV} found {len(char)} times - vanilla changed?')
    o, c = char[0][2], char[0][3]
    edits.append((o, c, no_advisor_while_ruling(text[o:c], f'characters/SOV.txt: {KHRUSHCHEV}')))
    for who, pair in ((MOLOTOV, INDIVIDUAL_SECURITY), (LITVINOV, COLLECTIVE_SECURITY)):
        char = [n for n in nodes if n[0] == who and n[4] == 1]
        if len(char) != 1:
            raise SystemExit(f'characters/SOV.txt: {who} found {len(char)} times - vanilla changed?')
        o, c = char[0][2], char[0][3]
        edits.append((o, c, our_focus_or(text[o:c], pair, 1, f'characters/SOV.txt: {who}')))
    edits += patch_ioffe(text, nodes)
    return VANILLA_HEADER.format(ver=ver) + apply_edits(text, edits)


# ---------------------------------------------------------------- agitprop (social direction)
# vanilla focus -> our focus that counts as it
AGITPROP = ('SOV_expand_the_agitprop', 'PUSSR_society_of_solidarity')
KOMSOMOL = ('SOV_the_komsomol', 'PUSSR_komsomol')
# vanilla scripted text -> (condition, text) put before the vanilla ones
SLOT_TEXTS = {
    'GetAppropriateFYPName': [  # economy direction: the tooltips name the plan in force
        ('has_completed_focus = PUSSR_socialist_development_plan', 'PUSSR_development_plan')],
    'GetCollectivistAndPossitiveFocuses': [  # the second slot
        ('has_completed_focus = PUSSR_gender_equality', 'SOV_paranoia_tooltip_null'),
        ('has_completed_focus = PUSSR_critical_theory', 'PUSSR_slot_locked_equality')],
    'GetKomsomolFocus': [  # the third slot
        ('has_completed_focus = PUSSR_komsomol', 'SOV_paranoia_tooltip_null'),
        ('has_completed_focus = PUSSR_critical_theory', 'PUSSR_slot_locked_komsomol')],
    'GetPropagandaCampaignsRequirementTooltip': [
        ('has_completed_focus = PUSSR_society_of_solidarity', 'propaganda_campaign_requirement_met_tt'),
        ('has_completed_focus = PUSSR_critical_theory', 'PUSSR_propaganda_requirement_not_met_tt')],
    # the paranoia window after the assassination of Stalin (12 December): the line of Beriya, the head of state, who
    # generates the paranoia until he is removed (PUSSR_assassination_success_effect); vanilla has the line commented out
    'GetLeaderTrait': [
        ('has_country_leader = { character = SOV_lavrenty_beriya ruling_only = yes } has_dlc = "La Resistance"',
         'PUSSR_paranoia_tooltip_beriya_lar'),
        ('has_country_leader = { character = SOV_lavrenty_beriya ruling_only = yes }',
         'PUSSR_paranoia_tooltip_beriya')],
}
# Focus 124 (7 December): three campaigns with the IDs 27-29 - the frames of their posters. On our path the posters come
# from our strips of 29 frames (interface/PUSSR_social.gfx; frames 1-26 are the vanilla ones), and the tooltip of a
# poster names the campaign (common/decisions/PUSSR_social_decisions.txt)
PARTY_CAMPAIGNS = {27: 'PUSSR_propaganda_regional_complaints', 28: 'PUSSR_propaganda_army_review',
                   29: 'PUSSR_propaganda_ministry_disputes'}
for _slot, _aged in (('Left', 1), ('Center', 2), ('Right', 3)):
    SLOT_TEXTS[f'GetPropaganda{_slot}SlotAge'] = [
        (f'has_completed_focus = PUSSR_critical_theory has_country_flag = SOV_propaganda_{_slot.lower()}_slot_is_old_flag',
         f'GFX_PUSSR_propaganda_strip_aged_{_aged}'),
        ('has_completed_focus = PUSSR_critical_theory', 'GFX_PUSSR_propaganda_strip')]
    SLOT_TEXTS[f'GetPropagandaCampaignEffects_{_slot}'] = [
        (f'check_variable = {{ SOV_poster_{_slot.lower()}_icon_frame = {_id} }}', _key)
        for _id, _key in PARTY_CAMPAIGNS.items()]


def our_focus_counts(text, pair, expected, where):
    """In every vanilla condition "OR = { has_completed_focus = <vanilla> ..." our focus counts too."""
    vanilla, ours = pair
    new, n = re.subn(r'(OR = \{[^\n]*\n(\t+))has_completed_focus = %s\b' % vanilla,
                     lambda m: f'{m.group(1)}has_completed_focus = {ours} # PUSSR\n{m.group(2)}has_completed_focus = {vanilla}',
                     text)
    if n != expected:
        raise SystemExit(f'{where}: {n} conditions with {vanilla}, expected {expected} - vanilla changed, review build.py')
    return new


def our_focus_or(text, pair, expected, where):
    """Every condition "has_completed_focus = <vanilla>" standing on its own line becomes "ours or vanilla"."""
    vanilla, ours = pair
    new, n = re.subn(r'(?m)^(\t+)has_completed_focus = %s\b[ \t]*(?=#|\r?$)' % vanilla,
                     lambda m: (f'{m.group(1)}OR = {{ has_completed_focus = {ours} '
                                f'has_completed_focus = {vanilla} }} # PUSSR '), text)
    if n != expected:
        raise SystemExit(f'{where}: {n} conditions with {vanilla}, expected {expected} - vanilla changed, review build.py')
    return new


# Campaigns whose `available` holds conditions besides the free slot (vanilla comment "# ID = N"). On our path such a
# campaign is only shown while they hold (D-117); the slot stays in `available`, so a campaign that lacks only a free
# slot is still listed. The vanilla campaign "Rebuild to glory" is the model: its conditions are in `visible`.
PROPAGANDA_SLOT = 'SOV_propaganda_poster_slot_available'
PROPAGANDA_CONDITIONAL = {3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 18, 21, 22, 25, 26}  # 17; 26: surrender_progress


def show_met_propaganda_only(text, where):
    nodes = scan_blocks(text)
    slot_line = re.compile(r'(?m)^[ \t]*%s = yes[ \t]*(#[^\n]*)?\n' % PROPAGANDA_SLOT)
    edits, found = [], set()
    for camp in nodes:
        if camp[4] != 1 or not (camp[0] or '').startswith('SOV_propaganda_'):
            continue
        ident = re.match(r'[ \t]*# ID = (\d+)', text[camp[2] + 1:camp[2] + 40])
        if not ident:
            raise SystemExit(f'{where}: {camp[0]} has no "# ID = N" comment - vanilla changed?')
        inside = {key: [n for n in nodes if n[0] == key and n[4] == 2 and camp[2] < n[1] < camp[3]]
                  for key in ('available', 'visible')}
        if len(inside['available']) != 1 or len(inside['visible']) != 1:
            raise SystemExit(f'{where}: {camp[0]} has no single "available" and "visible" - vanilla changed?')
        av, vis = inside['available'][0], inside['visible'][0]
        body = text[av[2] + 1:av[3]]
        if len(slot_line.findall(body + '\n')) != 1:
            raise SystemExit(f'{where}: {camp[0]}: the condition {PROPAGANDA_SLOT} is not found once - vanilla changed?')
        rest = [ln.rstrip() for ln in slot_line.sub('', body + '\n').split('\n') if ln.strip()]
        if not rest:
            continue
        found.add(int(ident.group(1)))
        end = vis[2] + 1 + len(text[vis[2] + 1:vis[3]].rstrip())
        edits.append((end, end,
                      '\n\t\t\tOR = { # PUSSR: on our path a campaign is shown only while its conditions hold\n'
                      '\t\t\t\tNOT = { has_completed_focus = PUSSR_critical_theory }\n'
                      '\t\t\t\tAND = {\n'
                      + ''.join('\t\t' + ln + '\n' for ln in rest)
                      + '\t\t\t\t}\n\t\t\t}'))
    if found != PROPAGANDA_CONDITIONAL:
        raise SystemExit(f'{where}: campaigns with conditions {sorted(found)}, expected '
                         f'{sorted(PROPAGANDA_CONDITIONAL)} - vanilla changed, review build.py')
    return apply_edits(text, edits)


def patch_decisions_sov(text, ver):
    text = our_focus_counts(text, AGITPROP, 9, 'decisions/SOV.txt')
    text = our_focus_counts(text, KOMSOMOL, 3, 'decisions/SOV.txt')
    text = our_focus_or(text, NATIONAL_ACADEMIES, 20, 'decisions/SOV.txt')
    text = show_met_propaganda_only(text, 'decisions/SOV.txt')
    return VANILLA_HEADER.format(ver=ver) + text


# focus 123 "Internationalisation of the Soviet Experience" allows releasing the Soviet republics, as the vanilla focus
# "Autonomous Soviet Republics" does (the author, 28.12.2026): the four conditions of the diplomatic triggers
RELEASE_REPUBLICS = ('SOV_autonomous_soviet_republics', 'PUSSR_internationalise_experience')


def patch_diplomacy_triggers(text, ver):
    return VANILLA_HEADER.format(ver=ver) + our_focus_or(text, RELEASE_REPUBLICS, 4, 'diplomacy_scripted_triggers.txt')


def patch_sov_decision_categories(text, ver):
    text = our_focus_counts(text, AGITPROP, 1, 'SOV_decision_categories.txt')
    return VANILLA_HEADER.format(ver=ver) + our_focus_or(text, NATIONAL_ACADEMIES, 1, 'SOV_decision_categories.txt')


# ---------------------------------------------------------------- industrial concerns (economy direction)
def patch_ideas_sov(text, ver):
    """Our focus "Reorganise Gosplan" opens the vanilla concern of "Foreign Experts" (Gosproyektstroy), our
    railway focus the concerns of the vanilla one (the Soviet Railways)."""
    text = our_focus_or(text, FOREIGN_EXPERTS, 1, 'ideas/SOV.txt')
    text = our_focus_or(text, RAILWAYS, 2, 'ideas/SOV.txt')
    try:
        parse(text)
    except SyntaxError:  # vanilla 1.20: the last brace, closing "ideas = {", is missing; the game reads it anyway
        text = text.rstrip() + '\n} # PUSSR: closes "ideas = {", missing in vanilla\n'
    # the icons of the author (14 December 2026): ideas = { category = { idea = {  - depth 2
    text = set_icons(text, 'ideas/SOV.txt', modifier_icon_keys(4), 2, 'picture')
    return VANILLA_HEADER.format(ver=ver) + text


# ---------------------------------------------------------------- trade laws (economy direction)
def socialist_economy_alternative(depth):
    """The line that lets our law "Socialist Economy" (any of its four variants) open a vanilla law: a custom tooltip, as
    vanilla writes the conditions of the mobilisation laws, so that the list of conditions names the law."""
    t = '\t' * depth
    return (f'{t}custom_trigger_tooltip = {{ # PUSSR: our law "Socialist Economy" opens it like the mobilisation laws\n'
            f'{t}\ttooltip = PUSSR_socialist_economy_law_tt\n'
            f'{t}\tPUSSR_has_socialist_economy_law = yes\n'
            f'{t}}}\n')


def patch_trade_laws(text, ver):
    """"Limited Exports" and "Closed Economy" are also opened by our law "Socialist Economy" (the author, 14 December 2026).
    In vanilla both are opened by a mobilisation law (partial, war economy, total), but our law stands in the same slot and
    replaces them, so a country with it could never pick the two laws. Limited Exports: one more alternative of the
    outer OR. Closed Economy: one more alternative next to war economy and total mobilisation; the war, the government and
    the other conditions of the vanilla law stay (so does the pact with Germany)."""
    head = '\t\tlimited_exports = {\n\t\t\tavailable = {\n\t\t\t\tOR = {\n'
    if text.count(head) != 1:
        raise SystemExit(f'_economic.txt: the head of the available block of limited_exports found {text.count(head)} '
                         'times, 1 expected - vanilla changed?')
    text = text.replace(head, head + socialist_economy_alternative(5))
    closed = re.search(r'(?ms)^\t\tclosed_economy = \{\n(?:(?!^\t\t\trule = \{).)*?'
                       r'^\t\t\t\t\thas_idea = tot_economic_mobilisation\n', text)
    if not closed:
        raise SystemExit('_economic.txt: has_idea = tot_economic_mobilisation in the available block of closed_economy '
                         'is not found - vanilla changed?')
    text = text[:closed.end()] + socialist_economy_alternative(5) + text[closed.end():]
    return VANILLA_HEADER.format(ver=ver) + text


def foreign_icon_files():
    """{file of the ideas of the game: {key: picture}} of the vanilla ideas of other countries that the USSR gets from
    their branches (the group `foreign` of PUSSR_art.MODIFIER_ICONS). Their sprites and keys are shared with other
    countries, so the file is copied and the picture of the idea changed: the icon changes for everyone who gets the idea
    (the author, 14 December 2026)."""
    out = {}
    for row in ART.MODIFIER_ICONS:
        for rel, key in row[6]:
            out.setdefault(rel, {})[key] = f'PUSSR_{row[1]}'
    return out


def patch_foreign_ideas(text, ver, rel, keys):
    """A vanilla file of the ideas of another country: only `picture` of the listed ideas is ours."""
    text = set_icons(text, rel, keys, 2, 'picture')
    return VANILLA_HEADER.format(ver=ver) + text


def patch_dynamic_modifiers(text, ver):
    """The icons of the author for the Soviet national spirits and modifiers of areas that vanilla keeps in a file
    of its own (the pictures of the DLC are not touched: the DLC has no files of common/, the names of the sprites are
    ours)."""
    text = set_icons(text, 'dynamic_modifiers/0_dynamic_modifiers.txt', modifier_icon_keys(5), 0, 'icon')
    return VANILLA_HEADER.format(ver=ver) + text


def patch_sov_mio(text, ver):
    """Our trait of GAZ (the author, 23 December 2026): the focus "The Means to Wage War" completes it
    (PUSSR_gaz_transport_trait_effect), production resource need -10% of trucks and mechanized equipment. It stands in
    the tree of the designer above the vanilla merge trait of GAZ (@materiel_1: x=9 y=2)."""
    head = list(re.finditer(r'(?m)^\tadd_trait = \{[ \t]*\n\t\ttoken = SOV_mio_trait_merge_automobile_tool_plant\b', text))
    if len(head) != 1:
        raise SystemExit(f'SOV_organization.txt: the merge trait of GAZ found {len(head)} times - vanilla changed?')
    trait = ('\tadd_trait = { # PUSSR: completed by our focus "The Means to Wage War"\n'
             '\t\ttoken = PUSSR_mio_trait_transport_resources\n'
             '\t\tname = PUSSR_mio_trait_transport_resources\n'
             '\t\ticon = GFX_generic_mio_trait_icon_resources\n'
             '\t\tspecial_trait_background = yes\n\n'
             '\t\tposition = { x=9 y=1 }\n'
             '\t\tlimit_to_equipment_type = { motorized_equipment mechanized_equipment }\n\n'
             '\t\tvisible = {\n\t\t\tFROM = {\n\t\t\t\toriginal_tag = SOV\n'
             '\t\t\t\thas_country_flag = PUSSR_stalin_removed_flag\n\t\t\t}\n\t\t}\n\n'
             '\t\tavailable = {\n\t\t\tFROM = { has_completed_focus = PUSSR_means_to_wage_war }\n\t\t}\n\n'
             '\t\tproduction_bonus = {\n\t\t\tproduction_resource_need_factor = -0.1\n\t\t}\n\t}\n\n')
    at = head[0].start()
    return VANILLA_HEADER.format(ver=ver) + text[:at] + trait + text[at:]


def patch_characters_pol(text, ver):
    """Gomulka gets our copy of the trait soviet_thaw: autonomy_gain -0.5 (the author, 23 December 2026). Only he
    carries the vanilla trait; common/country_leader/PUSSR_diplomacy_traits.txt holds the copy."""
    found = list(re.finditer(r'(?ms)^\tPOL_wladyslaw_gomulka = \{(?:(?!^\t\}).)*?traits = \{ (soviet_thaw) \}', text))
    if len(found) != 1 or text.count('soviet_thaw') != 1:
        raise SystemExit('characters/POL.txt: the trait soviet_thaw of Gomulka not as expected - vanilla changed?')
    start, end = found[0].span(1)
    return VANILLA_HEADER.format(ver=ver) + text[:start] + 'PUSSR_soviet_thaw' + text[end:]


def patch_nsb_soviet_scripted_loc(text, ver):
    for name, rows in SLOT_TEXTS.items():
        found = list(re.finditer(r'(?m)^\tname = %s\b[^\n]*\n' % name, text))
        if len(found) != 1:
            raise SystemExit(f'NSB_soviet_scripted_loc.txt: {name} found {len(found)} times - vanilla changed?')
        add = ''.join(f'\ttext = {{ # PUSSR\n\t\ttrigger = {{ {cond} }}\n\t\tlocalization_key = {key}\n\t}}\n'
                      for cond, key in rows)
        at = found[0].end()
        text = text[:at] + add + text[at:]
    return VANILLA_HEADER.format(ver=ver) + text


# vanilla event of NSB_Soviet.txt -> the scripted localisation that picks its picture: the author's photo on our path,
# the vanilla portrait of Stalin otherwise
NSB_PICTURES = (
    ('NSB_soviet_paranoia_system_events.01', 'GetPUSSRParanoiaPicture'),  # the start of Stalin's paranoia
    ('NSB_soviet_five_year_plan.01', 'GetPUSSRFiveYearPlanPicture'),  # the third five-year plan is cancelled
)


def patch_nsb_soviet_events(text, ver):
    """The events of NSB_PICTURES take their pictures from our scripted localisation. Nothing else changes."""
    for event, loc in NSB_PICTURES:
        found = list(re.finditer(r'(?ms)^\tid = %s\b(?:(?!^\}).)*?(^\tpicture = GFX_report_event_stalin_01)\b'
                                 % re.escape(event), text))
        if len(found) != 1:
            raise SystemExit(f'NSB_Soviet.txt: the picture of {event} found {len(found)} times - vanilla changed?')
        start, end = found[0].span(1)
        text = text[:start] + f'\tpicture = [{loc}]' + text[end:]
    return VANILLA_HEADER.format(ver=ver) + text


# ---------------------------------------------------------------- the screen of the choice of a country
def patch_bookmark_1936(text, ver):
    """Both entries of the Soviet Union (with and without No Step Back) show our focuses. Nothing else changes."""
    block = r'(?ms)(^\t\t"SOV"=\{(?:(?!^\t\t\}).)*?^\t\t\tfocuses = \{\n)(?:^\t\t\t\t\w+\n)+'
    new = ''.join(f'\t\t\t\t{focus}\n' for focus in ST.SCREEN_1936_FOCUSES)  # the data: src/PUSSR_start.py
    text, found = re.subn(block, lambda m: m.group(1) + new, text)
    if found != 2:
        raise SystemExit(f'the_gathering_storm.txt: focuses of "SOV" found {found} times, 2 expected - vanilla changed?')
    return VANILLA_HEADER.format(ver=ver) + text


def patch_bookmark_1939(text, ver):
    """The screen of 1939: the one entry of the Soviet Union shows three of our fake ideas (the dynamic modifiers of the
    hero's path) and three of our focuses (the author, 13 December 2026). Nothing else changes. The entry has no
    quotes around the tag and no DLC condition, unlike the one of 1936."""
    block = (r'(?ms)(^\t\tSOV = \{(?:(?!^\t\t\}).)*?^\t\t\tideas = \{\n)(?:^\t\t\t\t\w+\n)+(^\t\t\t\}\n'
             r'\t\t\tfocuses = \{\n)(?:^\t\t\t\t\w+\n)+')
    ideas = ''.join(f'\t\t\t\t{idea}\n' for idea in ST.SCREEN_1939_IDEAS)
    focuses = ''.join(f'\t\t\t\t{focus}\n' for focus in ST.SCREEN_1939_FOCUSES)
    text, found = re.subn(block, lambda m: m.group(1) + ideas + m.group(2) + focuses, text)
    if found != 1:
        raise SystemExit(f'blitzkrieg.txt: the entry of SOV found {found} times, 1 expected - vanilla changed?')
    # the portrait of the Soviet Union: Alla Pervomayskaya (the author, 13 December), as vanilla shows the Emperor for Japan
    sov = re.compile(r'(?ms)^\t\tSOV = \{.*?^\t\t\}\n').findall(text)
    if len(sov) != 1 or sov[0].count('\t\t\tversion = base_game\n') != 1 or sov[0].count('\t\t\tideology = communism\n') != 1:
        raise SystemExit('blitzkrieg.txt: the entry of SOV not found as expected - vanilla changed?')
    text = text.replace(sov[0], sov[0].replace('\t\t\tversion = base_game\n',
                                               f'\t\t\tversion = base_game\n\t\t\toverride_leader_portrait = {ST.SCREEN_1939_PORTRAIT}\n'))
    # the entry of Spain: the Republic won (the author, 13 December): its ideology, three spirits and three focuses
    entry = re.compile(r'(?ms)^\t\t"SPR"=\{.*?^\t\t\}\n')
    spr = entry.findall(text)
    if len(spr) != 1 or spr[0].count('ideology = fascism\n') != 1:
        raise SystemExit('blitzkrieg.txt: the entry of "SPR" not found as expected - vanilla changed?')
    new = spr[0].replace('ideology = fascism\n', f'ideology = {ST.SCREEN_1939_SPAIN_IDEOLOGY}\n')
    new, n1 = re.subn(r'(?ms)(^\t\t\tideas = \{\n)(?:^\t\t\t\t\w+\n)+',
                      lambda m: m.group(1) + ''.join(f'\t\t\t\t{i}\n' for i in ST.SCREEN_1939_SPAIN_IDEAS), new)
    new, n2 = re.subn(r'(?ms)(^\t\t\tfocuses = \{\n)(?:^\t\t\t\t\w+\n)+',
                      lambda m: m.group(1) + ''.join(f'\t\t\t\t{f}\n' for f in ST.SCREEN_1939_SPAIN_FOCUSES), new)
    if (n1, n2) != (1, 1):
        raise SystemExit('blitzkrieg.txt: the ideas or the focuses of "SPR" not found as expected - vanilla changed?')
    text = text.replace(spr[0], new)
    return VANILLA_HEADER.format(ver=ver) + text


def patch_history_baltic(text, ver, tag):
    """The popularity of the ideologies of Estonia, Latvia or Lithuania on the screen of the choice of a country of 1939 (the author, 14 December
    2026: the share of the communists on the screen was wrong, and Lithuania must have 35%). The screen reads the history, not on_startup (where
    PUSSR_start_1939_world_effect sets the same numbers again), so the numbers of the save go into one more block 1939.1.1 at the end of the file.
    The rest of the file stays; the data: src/PUSSR_start.py START_1939_POPULARITY."""
    pop = ''.join(f'\t\t{party} = {value}\n' for party, value in ST.START_1939_POPULARITY[tag].items())
    block = ('\n# PUSSR: start of 1939 - the popularity of the save with the Soviet support (the author, 14 December 2026): the screen of the choice of\n'
             '# a country reads the history, not on_startup\n1939.1.1 = {\n\tset_popularities = {\n' + pop + '\t}\n}\n')
    return VANILLA_HEADER.format(ver=ver) + text.rstrip('\n') + '\n' + block


def patch_history_spr(text, ver):
    """The scenario of 1939: the Spanish Civil War ended in the victory of the Republic (the save of the author).
    Vanilla makes the winner the tag SPR itself (the flag and the cosmetic tag of the Nationalists, their focuses,
    their party), and so do we, with the Republic: its cosmetic tag, its focuses (unlock, without rewards), its
    government (democracy 50 / communism 50, Azana), its spirits. Both branches of the block (with "La Resistance"
    and without) change; the rest of the block (the divisions, the technologies) stays. Every part must be found
    exactly once, or the build stops (the game changed the block). The data: src/PUSSR_start.py."""
    def swap(old, new, what):
        nonlocal text
        if text.count(old) != 1:
            raise SystemExit(f'SPR history: "{what}" found {text.count(old)} times - vanilla changed?')
        text = text.replace(old, new)

    pop = ''.join(f'\t\t\t{party} = {value}\n' for party, value in ST.SPAIN_REPUBLIC_POPULARITY)
    focuses = ''.join(f'\t\tunlock_national_focus = {f}\n' for f in ST.SPAIN_REPUBLIC_FOCUSES)
    ideas = ''.join(f'\t\t\t{i}\n' for i in ST.SPAIN_REPUBLIC_IDEAS)
    ideas_no_lar = ''.join(f'\t\t\t{i}\n' for i in ST.SPAIN_REPUBLIC_IDEAS if i not in ST.SPAIN_NO_LAR_SKIP_IDEAS)
    politics = ('\t\tset_politics = {\n\t\t\truling_party = democratic\n\t\t\tlast_election = "1934.3.26"\n'
                '\t\t\telection_frequency = 60\n\t\t\telections_allowed = no\n\t\t}\n'
                f'\t\tset_popularities = {{\n{pop}\t\t}}\n')
    leader = (f'\t\t{ST.SPAIN_LEADER} = {{\n\t\t\tadd_country_leader_role = {{\n\t\t\t\tpromote_leader = yes\n'
              '\t\t\t\tcountry_leader = {\n\t\t\t\t\tideology = conservatism\n\t\t\t\t\ttraits = { figurehead_president }\n'
              '\t\t\t\t\texpire = "1965.1.1"\n\t\t\t\t}\n\t\t\t}\n\t\t}\n')
    # with "La Resistance": from the flag of the Nationalists to the end of their popularity
    first = '\t\tset_country_flag = SPR_nationalist_spain_flag\n'
    last = '\t\tset_popularities = {\n\t\t\tdemocratic = 17\n\t\t\tneutrality = 38\n\t\t\tfascism = 45\n\t\t}\n'
    i, j = text.find(first), text.find(last)
    if text.count(first) != 1 or text.count(last) != 1 or not 0 < i < j:
        raise SystemExit('SPR history: the Nationalist part of the block not found as expected - vanilla changed?')
    j += len(last)
    swap('\t\tremove_ideas = {\n\t\t\tSPR_military_disloyalty\n\t\t\tSPR_political_violence\n\t\t\tSPR_national_strikes_3\n\t\t}\n',
         '\t\tremove_ideas = {\n\t\t\tSPR_military_disloyalty\n\t\t\tSPR_political_violence\n\t\t\tSPR_national_strikes_3\n'
         + ''.join(f'\t\t\t{i}\n' for i in ST.SPAIN_REMOVE_IDEAS) + '\t\t}\n', 'the ideas the Republic gets rid of')
    i, j = text.find(first), text.find(last)
    j += len(last)   # the last block of the Nationalists goes too (14 December 2026: it stayed, and 17 / 38 / 45 overrode our 50 / 50 in the branch with "La Resistance")
    new = ('\t\t# PUSSR: start of 1939 - the Republic won (the save of the author): the Nationalist part is replaced\n'
           '\t\tset_country_flag = SPR_republican_spain_flag\n\t\tset_cosmetic_tag = SPR_republican_spain\n'
           + focuses
           + '\t\tevery_unit_leader = {\n\t\t\tlimit = {\n\t\t\t\thas_trait = trait_SPA_nationalist_sympathies\n\t\t\t}\n'
             '\t\t\tretire = yes\n\t\t}\n'
           + politics
           + f'\t\tadd_ideas = {{\n{ideas}\t\t}}\n'
           + leader)
    text = text[:i] + new + text[j:]
    # without "La Resistance": the generic focuses stay; the party and the popularity change
    swap('\t\tset_politics = {\n\t\t\truling_party = fascism\n\t\t\tlast_election = "1934.3.26"\n'
         '\t\t\telection_frequency = 60\n\t\t\telections_allowed = no\n\t\t}\n'
         '\t\tset_popularities = {\n\t\t\tdemocratic = 22\n\t\t\tfascism = 76\n\t\t\tcommunism = 2\n\t\t}\n',
         '\t\t# PUSSR: start of 1939 - the Republic won (the save of the author)\n'
         '\t\tset_country_flag = SPR_republican_spain_flag\n\t\tset_cosmetic_tag = SPR_republican_spain\n'
         + politics + f'\t\tadd_ideas = {{\n{ideas_no_lar}\t\t}}\n' + leader, 'the party of the branch without La Resistance')
    swap('\tset_global_flag = scw_over\n\tadd_timed_idea = { idea = SPA_recovering_from_civil_war days = 1095 }\n',
         '\tset_global_flag = scw_over\n'
         + ''.join(f'\tset_global_flag = {f} # PUSSR: the Republic won\n' for f in ST.SPAIN_GLOBAL_FLAGS),
         'the end of the block')
    return VANILLA_HEADER.format(ver=ver) + text


# ---------------------------------------------------------------- the start of 1939 (the author, 13 December 2026)
START_HEADER = (
    "# =====================================================================\n"
    "# GENERATED by progressive_ussr/_dev/build.py from _dev/src/PUSSR_start.py.\n"
    "# DO NOT EDIT BY HAND - edit the source and rebuild.\n"
    "# The state of the world and of the Soviet Union in the save of the author, 24 August 1939.\n"
    "# =====================================================================\n"
)


def gen_start_effects():
    """The scripted effects of the scenario of 1939: the world (the Baltic states, the Comintern slots, Turkey) and the
    Soviet Union (the path of the hero as a state). Called once by on_startup (common/on_actions/PUSSR_start_on_actions.txt)
    when the game starts on a date after 1939.1.1. The data: src/PUSSR_start.py. What the focuses of the path would
    give is not given by them (unlock_national_focus makes a focus done without its reward): the effects below set
    it from the save, in the order the mod itself would have set it."""
    out = [START_HEADER]
    # ---- the world
    w = ['PUSSR_start_1939_world_effect = {',
         '\t# the Baltic states: the popularity of the ideologies as in the save (the Soviet support of the author shows here)']
    for tag, pop in ST.START_1939_POPULARITY.items():
        w.append(f'\t{tag} = {{')
        w.append('\t\tset_popularities = {')
        w += [f'\t\t\t{party} = {value}' for party, value in pop.items()]
        w += ['\t\t}', '\t}']
    w += ['\t# the Spanish Republic won: the Nationalists are gone, and so is the Italian help they had (vanilla gives it in',
          '\t# history/countries/ITA - Italy.txt:590); the Republic is the tag SPR (history/countries/SPR - Spain.txt)',
          '\tSPR = { remove_opinion_modifier = { target = ITA modifier = ita_supported_spain_civil_war } }']
    w += [f'\tSPR = {{ add_timed_idea = {{ idea = {idea} days = {days} }} }}' for idea, days in ST.SPAIN_TIMED_IDEAS]
    w += [
          '\t# the choice of the author in the vanilla event bftb_turkey.79: a pact of non-aggression with Turkey',
          '\tSOV = {',
          '\t\tdiplomatic_relation = { country = TUR relation = non_aggression_pact active = yes }',
          '\t\tset_country_flag = TUR_soviet_turkish_pact',
          '\t}', '}']
    out.append('\n'.join(w) + '\n')
    # ---- the Soviet Union
    s = ['PUSSR_start_1939_sov_effect = {',
         '\t# 1. the tree of the path and its focuses: done, without the rewards (what they gave is set below)',
         '\tload_focus_tree = { tree = PUSSR_focus_tree keep_completed = yes }']
    s += [f'\tunlock_national_focus = {f}' for f in ST.START_1939_FOCUSES]
    s += ['\t# 2. spirits and laws', ]
    for idea in ST.START_1939_REMOVE_IDEAS:
        s += [f'\tif = {{ limit = {{ has_idea = {idea} }} remove_ideas = {idea} }}']
    s += [f'\tadd_ideas = {idea}' for idea in ST.START_1939_ADD_IDEAS]
    s += [f'\tadd_timed_idea = {{ idea = {idea} days = {days} }}' for idea, days in ST.START_1939_TIMED_IDEAS]
    s += [f'\tSOV = {{ set_occupation_law = {ST.START_1939_OCCUPATION_LAW} }} # PREV must be SOV for the default law',
          '\tadd_tech_bonus = { name = PUSSR_reorganise_gosplan bonus = 0.5 uses = 1 category = industry }',
          '\t# the focus of the Red Fleet (the author, 23 December 2026): the experience and the bonus of ships',
          '\tnavy_experience = 25',
          '\tadd_tech_bonus = { name = ships_bonus bonus = 1.0 uses = 2 category = naval_equipment }',
          '\t# 3. the dynamic modifiers of the path: the effects of the mod put them in place (they take the vanilla ones',
          '\t# off), the lines come from the save in step 4',
          '\tPUSSR_replace_five_year_plan_effect = yes',
          '\tPUSSR_defence_takeover_effect = yes',
          '\tPUSSR_red_army_takeover_effect = yes',
          '\tPUSSR_soviet_airforce_takeover_effect = yes',
          '\tPUSSR_comintern_spirit_effect = yes',
          '\tset_variable = { PUSSR_sol_conscription = 0.01 }',
          '\tset_variable = { PUSSR_sol_population = 0.05 }',
          '\tadd_dynamic_modifier = { modifier = PUSSR_soviet_solidarity }',
          '\tadd_dynamic_modifier = { modifier = SOV_ussr_academy_of_sciences_dynamic_modifier }',
          '\tadd_dynamic_modifier = { modifier = PUSSR_science_infrastructure }',
          '\t# 4. the lines of the modifiers: the variables of the save']
    s += [f'\tset_variable = {{ {name} = {value} }}' for name, value in ST.START_1939_VARIABLES]
    s += ['\tforce_update_dynamic_modifier = yes', '\t# 5. flags of the path']
    s += [f'\tset_country_flag = {f}' for f in ST.START_1939_FLAGS]
    s += ['\t# 6. the technologies and the research slot are set by the history (PUSSR_start_1939_history_effect): from here on the game would',
          '\t# show a window "technology researched" for every one of them',
          '\t# 7. the people: the hero rules (the effect of the mod: flags, the leader, the template of the NKVD, the end of',
          '\t# the paranoia, Beriya, the elections), then Stalin goes (the other way round leaves the party without a leader for a',
          '\t# moment, and the game makes one up), then the politics of the save',
          '\tPUSSR_hero_takes_power_effect = yes',
          '\tretire_character = SOV_iosif_stalin',
          f'\tretire_character = {ST.SCREEN_1939_PORTRAIT} # the leader of the screen of the choice of a country (the history of 1939)',
          '\tclr_country_flag = PUSSR_election_date_reset_flag',
          '\tset_politics = {',
          '\t\truling_party = communism',
          f'\t\tlast_election = "{ST.START_1939_ELECTION_LAST}"',
          '\t\telection_frequency = 48',
          '\t\telections_allowed = yes',
          '\t}',
          '\tset_popularities = { communism = 100 }',
          f'\tset_stability = {ST.START_1939_STABILITY}',
          f'\tset_war_support = {ST.START_1939_WAR_SUPPORT}']
    s += ['\t# the history of the game hires Yagoda; the vanilla block took him away with the purges (cut)',
          '\tif = { limit = { has_idea = SOV_genrikh_yagoda } remove_ideas = SOV_genrikh_yagoda }']
    s += [f'\tactivate_advisor = {c}' for c in ST.START_1939_ADVISORS]
    s += ['\tPUSSR_exiles_return_effect = yes # as the focus 12 does: no prison bars on the portraits, the flags of exile gone',
          '\tPUSSR_make_union_organizer_effect = yes # the trait of Tomsky']
    b = ST.START_1939_BERZARIN
    s += ['\t# 7a. the commanders of the save (the author, 13 December: Berzarin is a general raised to an advisor of the high command)',
          f'\t{b["character"]} = {{']
    s += [f'\t\tadd_unit_leader_trait = {trait}' for trait in b['traits']]
    s += [f'\t\tadd_skill_level = {b["skill_levels"]}']
    for skill, aim, points in b['skills']:   # the points the level did not give by itself: one at a time, up to the aim
        s += [f'\t\tif = {{ limit = {{ {skill}_skill_level < {aim} }} add_{skill} = 1 }}' for _ in range(points)]
    adv = b['advisor']
    s += [f'\t\tgain_xp = {b["xp"]}', '\t}',
          f'\tadd_advisor_role = {{ character = {b["character"]} advisor = {{ slot = {adv["slot"]} ledger = {adv["ledger"]} cost = {adv["cost"]} '
          f'idea_token = {adv["idea_token"]} traits = {{ {" ".join(adv["traits"])} }} }} activate = yes }}']
    s += [f'\t{c} = {{ promote_leader = yes }}' for c in ST.START_1939_FIELD_MARSHALS]
    s += [f'\t{c} = {{ gain_xp = {x} }}' for c, x in ST.START_1939_LEADER_XP]
    s += ['\t# 8. the slots of the Comintern: the tab of the decisions as the author left it',
          '\tPUSSR_ci_init_effect = yes']
    for i, tag in enumerate(ST.START_1939_COMINTERN_OPEN, 1):
        s += [f'\tset_variable = {{ PUSSR_ci_pick_slot = {i} }}', f'\t{tag} = {{ PUSSR_ci_add_open_effect = yes }}']
    for tag in ST.START_1939_COMINTERN_SECURITY:
        s += [f'\t{tag} = {{ PUSSR_ci_add_security_effect = yes }}']
    # 8a. the faction (the author, 13 December: the goals and the rules as in the save): "No Compromise, No Surrender" holds the goals
    s += ['\t# 8a. the goals and the rules of the faction of the Comintern (the faction itself is made by the history: SOV, MON, TAN)',
          '\tif = {', '\t\tlimit = { has_dlc = "No Compromise, No Surrender" is_faction_leader = yes }']
    s += [f'\t\tadd_faction_goal_slot = {{ category = {cat} value = {n} }}' for cat, n in ST.START_1939_FACTION_GOAL_SLOTS]
    s += [f'\t\tadd_faction_goal = {g}' for g in ST.START_1939_FACTION_GOALS]
    s += [f'\t\tset_faction_rule = {r}' for r in ST.START_1939_FACTION_RULES]
    s += ['\t\tset_faction_research_unlocked = yes', '\t\tset_faction_military_unlocked = yes', '\t}']
    s += ['\t# the manifest "Communist Hegemony" of focus 107 (28.12.2026): seen at the first frame, not after the first day',
          '\tif = { limit = { is_faction_leader = yes } PUSSR_hegemony_set_effect = yes }']
    # 8b. the spy master of the faction (La Resistance); the agency, its upgrades and the operatives are made by the history (14 December:
    # the player sees them at the first frame, not after the first day)
    s += ['\t# 8b. the spy master of the faction: the agency, its upgrades and the operatives are made by the history',
          '\tif = {', '\t\tlimit = { has_dlc = "La Resistance" has_intelligence_agency = yes is_faction_leader = yes }',
          '\t\tset_faction_spymaster = yes', '\t}']
    # the operatives of the save: called by the history effect right after the agency is made (the run of 13 December made them on the
    # second day and found the agency with 3 slots, none hired); the first ones go straight into the agency, as many as it has slots
    # (START_1939_OPERATIVES_STRAIGHT), the others wait in the list of the spy master (the way vanilla makes its operatives)
    ops = ['PUSSR_start_1939_operatives_effect = {', '\tif = {', '\t\tlimit = { has_dlc = "La Resistance" has_intelligence_agency = yes }']
    hired = 0
    for name, gfx, traits, nats, gender, straight in ST.START_1939_OPERATIVES:
        straight = straight and hired < ST.START_1939_OPERATIVES_STRAIGHT
        hired += straight
        ops += ['\t\tcreate_operative_leader = {', f'\t\t\tname = {name}'] + ([f'\t\t\tGFX = {gfx}'] if gfx else []) + [
                f'\t\t\ttraits = {{ {" ".join(traits)} }}', f'\t\t\tnationalities = {{ {" ".join(nats)} }}', f'\t\t\tgender = {gender}']
        ops += ['\t\t\tbypass_recruitment = yes'] if straight else ['\t\t\tbypass_recruitment = no', '\t\t\tavailable_to_spy_master = yes']
        ops += ['\t\t}']
    ops += ['\t}', '}']
    out.append('\n'.join(ops) + '\n')
    # 9. the buildings, the experimental complex of Leningrad and the project "Park" are made by the history (see the history effect above)
    s += ['\t# 9. the buildings, the complex of Leningrad and the project "Park" are made by the history (PUSSR_start_1939_history_effect)',
          '\tPUSSR_refresh_region_picks_effect = yes # the regions the focuses build in']
    # 9b. the production lines as the author set them (the vanilla lines are cut out of the three files of 1939: build.py strip_oob_production)
    s += ['\t# 9b. the production lines of the save (the author, 13 December): the types of the dlc inside their branches, the vanilla lines of']
    s += ['\t# the files of 1939 are cut out (build.py strip_oob_production); no stock, no ships (the save has no ship lines)']
    for dlc in ('No Step Back', 'By Blood Alone', None):
        lines = [x for x in ST.START_1939_PRODUCTION if x[0] == dlc]
        pad = '\t'
        if dlc:
            s += [f'\tif = {{ limit = {{ has_dlc = "{dlc}" }}']
            pad = '\t\t'
        for _, etype, version, factories, progress, eff, org in lines:
            eq = f'type = {etype} creator = "SOV"' + (f' version_name = "{version}"' if version else '')
            s += [f'{pad}add_equipment_production = {{ equipment = {{ {eq} }} requested_factories = {factories} progress = {progress} '
                  f'efficiency = {eff}' + (f' industrial_manufacturer = mio:{org}' if org else '') + ' }']
        if dlc:
            s += ['\t}']
    s += ['\t# 10. the political power of the start: the one change of the author over the save (the last line)',
          f'\tset_political_power = {ST.START_1939_POLITICAL_POWER}', '}']
    out.append('\n'.join(s) + '\n')
    out.append(gen_start_history_effect())
    return '\n'.join(out)


def gen_start_history_effect():
    """What the player must see at the first frame of the game, before any day has passed (the author, 14 December 2026: the factories,
    the technologies, the agency, the project "Park" and the complex of Leningrad stood in place only after the first day). The effects
    of on_startup run on the first tick, and the screens count their numbers once a day; the history of a country is applied when the
    world is made, as vanilla sets its starting world (FIN - Finland.txt:565-575 builds with instant_build; technologies in every history;
    GER - Germany.txt:511 makes the agency). The effect is called from the LAST block 1939.1.1 of history/countries/SOV - Soviet union.txt
    (patch_history). What the history cannot hold stays in on_startup (the architect, 14 December): the tree and the focuses, the hero,
    the spirits, the advisors, the faction, the production lines, the world."""
    h = ['PUSSR_start_1939_history_effect = {',
         '\t# 1. the technologies and the research slot (vanilla histories do this; set from on_startup the game shows a window for each one)',
         '\tset_technology = {']
    h += [f'\t\t{tech} = 1' for tech in ST.START_1939_TECHNOLOGIES]
    h += ['\t}', '\tadd_research_slot = 1 # the academy of sciences (the history gives 3, the save has 4)',
          '\t# 2. the buildings of the regions of the Soviet Union as the save has them: first down to the save where vanilla 1939 has more (the',
          '\t# save began in 1936), then the shared slots the levels of the save need, then up to the save (the focuses of the path built them,',
          '\t# their rewards are not given)']
    for state, building, level in getattr(ST, 'START_1939_BUILDINGS_REMOVE', ()):
        h += [f'\tremove_building = {{ type = {building} level = {level} state = {state} }}']
    for state, slots in getattr(ST, 'START_1939_EXTRA_SLOTS', ()):
        h += [f'\t{state} = {{ add_extra_state_shared_building_slots = {slots} }}']
    for state, building, level in getattr(ST, 'START_1939_BUILDINGS', ()):
        h += [f'\t{state} = {{ add_building_construction = {{ type = {building} level = {level} instant_build = yes }} }}']
    h += ['\t# 3. the experimental complex of Socio-Economic Development in Leningrad (the focus "Technology Park Leningrad" is done): the same',
          '\t# command as PUSSR_leningrad_technopark_effect, without its condition can_construct_building (the run of 13 December did not',
          '\t# build it); if it is still missing, the daily hook of PUSSR_start_on_actions.txt builds it and sets PUSSR_start_1939_facility_late',
          '\t195 = {', '\t\tif = {', '\t\t\tlimit = { NOT = { PUSSR_state_has_facility = yes } }',
          '\t\t\tadd_building_construction = { type = PUSSR_socioeconomic_facility level = 1 instant_build = yes province = 3151 }',
          '\t\t}', '\t}',
          '\t# 3a. the experimental complex of land warfare in Gorky (the focus of machine building is done, 23 December',
          '\t# 2026); the insurance is in PUSSR_start_on_actions.txt, as for Leningrad',
          '\t252 = {', '\t\tif = {', '\t\t\tlimit = { NOT = { PUSSR_state_has_facility = yes } }',
          '\t\t\tadd_building_construction = { type = land_facility level = 1 instant_build = yes province = 11375 }',
          '\t\t}', '\t}',
          '\t# 4. the special project "Park" is completed (the author, 13 December: its reward from the first day): the technology, the park in',
          '\t# Volgograd and its slot; the scientist stays free, the complex waits for the player\'s next project',
          '\tPUSSR_sp_park_done_at_start_effect = yes',
          '\t# 5. the intelligence agency of the save (La Resistance): the agency, the upgrades, then the operatives (the history of 1939 no longer',
          '\t# makes the vanilla four: patch_history); the spy master of the faction is set by on_startup',
          '\tif = {', '\t\tlimit = { has_dlc = "La Resistance" }', '\t\tcreate_intelligence_agency = yes # the historical name and logo']
    h += [f'\t\tupgrade_intelligence_agency = {u}' for u in ST.START_1939_AGENCY_UPGRADES]
    h += ['\t\tPUSSR_start_1939_operatives_effect = yes', '\t}',
          '\t# 6. the elections for the screen of the choice of a country (it reads the history): the last were on 20 December 1936, the next in',
          '\t# December 1940. The hero\'s effect in on_startup shortens the term for a moment and the start effect sets 48 months again',
          '\tset_politics = {', '\t\truling_party = communism', f'\t\tlast_election = "{ST.START_1939_ELECTION_LAST}"',
          '\t\telection_frequency = 48', '\t\telections_allowed = yes', '\t}',
          '\t# the flag of this effect (not the flag PUSSR_start_1939_done of on_startup: that one tells on_startup it has run); the tests read it',
          '\tset_global_flag = PUSSR_start_1939_history', '}']
    return '\n'.join(h) + '\n'


# ---------------------------------------------------------------- focus view
FOCUS_DESC_HEIGHT = 108   # px: the description box of the focus details window (vanilla 70)
# With a scroll bar the visible width is smaller than the width the lines are wrapped to by twice the border, so
# any border cuts the ends of the lines. No border; the left edge moves right, away from the edge of the window.
FOCUS_DESC_LEFT = 50      # px (vanilla 34); the right edge stays: 34 + 485
FOCUS_DESC_SCROLL = True  # a scroll bar for descriptions that are longer still


def patch_focus_gui(text, ver):
    """The description of a focus in the focus details window (it opens on a click on a focus): vanilla gives
    it a box of 70 px - four lines - and cuts the rest. The box grows to the free space above the "Effect"
    bar (six lines) and gets a scroll bar, like the reward text below it, for anything longer."""
    view = text.find('name = "national_focus_detail_view"')
    desc = text.find('name = "desc"', view)
    m = re.compile(r'maxHeight\s*=\s*70[^\n]*\n').search(text, desc)
    end = text.find('instantTextboxType', desc)  # the next element: the box ends before it
    if view < 0 or desc < 0 or not m or m.start() > end or 'scrollbarType' in text[desc:end]:
        raise SystemExit('nationalfocusview.gui: the description box was not found as expected - vanilla changed?')
    lines = ('\t\t\tmaxHeight = %d # PUSSR: vanilla 70\n' % FOCUS_DESC_HEIGHT
             + ('\t\t\tscrollbarType = standardtext_slider # PUSSR: long descriptions scroll\n' if FOCUS_DESC_SCROLL else ''))
    head = text[:m.start()]
    for old, new in (('position = { x = 34 y = 250 }', f'position = {{ x = {FOCUS_DESC_LEFT} y = 250 }} # PUSSR'),
                     ('borderSize = {x = 5 y = 0}', 'borderSize = {x = 0 y = 0} # PUSSR'),
                     ('maxWidth = 485', f'maxWidth = {34 + 485 - FOCUS_DESC_LEFT} # PUSSR')):
        if head.count(old, desc) != 1:
            raise SystemExit(f'nationalfocusview.gui: "{old}" of the description not found - vanilla changed?')
        head = head[:desc] + head[desc:].replace(old, new)
    return ('# GENERATED by progressive_ussr/_dev/build.py from vanilla HOI4 %s - do not edit by hand\n' % ver
            + head + lines.lstrip('\t') + text[m.end():])


# ---------------------------------------------------------------- construction window
PLATE_TOP, PLATE_HEIGHT = 12, 36  # px: the visible part of the header plate (GFX_diplo_details_header at y = 9)


def patch_construction_gui(text, ver):
    """The headers of the building groups: vanilla fits one line only, Russian needs two, and the second one fell
    off the plate. The text box becomes as high as the plate and the text stands in the middle of it."""
    for name in ('state_constructions_text', 'shared_constructions_text', 'province_constructions_text',
                 'facility_constructions_text'):
        at = text.find(f'name = "{name}"')
        end = text.find('}\n\t\t\t\t\n', at)
        block = text[at:end]
        new, n1 = re.subn(r'position = \{ x = 60 y = 20 \}', f'position = {{ x = 60 y = {PLATE_TOP} }} # PUSSR', block)
        new, n2 = re.subn(r'maxHeight = 10\b', f'maxHeight = {PLATE_HEIGHT} # PUSSR\n\t\t\t\t\tmultiline = yes\n'
                                               '\t\t\t\t\tvertical_alignment = center', new)
        if at < 0 or end < 0 or (n1, n2) != (1, 1):
            raise SystemExit(f'countryconstructionsview.gui: {name} not found as expected - vanilla changed?')
        text = text[:at] + new + text[end:]
    return '# GENERATED by progressive_ussr/_dev/build.py from vanilla HOI4 %s - do not edit by hand\n' % ver + text


# ---------------------------------------------------------------- scientists: a fifth area of special projects
def in_gui_element(text, element, changes, where):
    """Replace exact strings inside the .gui block that starts with name = "<element>"; each must occur once."""
    nodes = scan_blocks(text)
    found = [n for n in nodes
             if re.match(r'\{(\s|#[^\n]*\n)*name\s*=\s*"%s"' % element, text[n[2]:n[3] + 1])]
    if len(found) != 1:
        raise SystemExit(f'{where}: element {element} found {len(found)} times - vanilla changed?')
    o, c = found[0][2], found[0][3] + 1
    block = text[o:c]
    for old, new in changes:
        if block.count(old) != 1:
            raise SystemExit(f'{where}: {element}: "{old}" found {block.count(old)} times - vanilla changed?')
        block = block.replace(old, new)
    return text[:o] + block + text[c:]


GUI_HEADER = '# GENERATED by progressive_ussr/_dev/build.py from vanilla HOI4 %s - do not edit by hand\n'


def patch_scientist_roster_gui(text, ver):
    """The window that picks a scientist: the sort buttons of five areas fit under the top edge (vanilla places
    them for four), and the levels of a scientist with several areas stand apart and inside the card."""
    where = 'scientist_roster.gui'
    text = in_gui_element(text, 'specialization_sort_entry', [
        ('position = { x = 95 y = 15 }', 'position = { x = 55 y = 15 } # PUSSR'),
        ('position = { x = 110 y = 15}', 'position = { x = 70 y = 15} # PUSSR')], where)
    text = in_gui_element(text, 'skill_levels', [
        ('position = { x = 450 y = 10 }', 'position = { x = 340 y = 10 } # PUSSR'),
        ('size = { width = 200 height = 40 }', 'size = { width = 165 height = 40 } # PUSSR'),
        ('slotsize = { width = 35 height = 40 }', 'slotsize = { width = 55 height = 40 } # PUSSR'),
        ('max_slots_horizontal = 4', 'max_slots_horizontal = 3 # PUSSR')], where)
    return GUI_HEADER % ver + text


def patch_facility_roster_gui(text, ver):
    """The card of the scientist of a project: the levels of several areas stand apart. The list of the areas of the
    experimental facilities: five rows without scrolling (vanilla four, 37 points each), our background with five
    coloured bands and the row of the technology parks, and the bottom window with its buttons one row lower:
    our scripted window of the parks takes the place at its top (common/scripted_guis/PUSSR_probe_ribbon...)."""
    where = 'facility_roster.gui'
    text = in_gui_element(text, 'skill_levels', [
        ('slotsize = { width = 35 height = 40 }', 'slotsize = { width = 50 height = 40 } # PUSSR'),
        ('max_slots_horizontal = 6', 'max_slots_horizontal = 4 # PUSSR')], where)
    text = in_gui_element(text, 'facilities_view', [
        ('spriteType = "GFX_sp_top_bg"', 'spriteType = "GFX_PUSSR_sp_top_bg" # PUSSR')], where)
    text = in_gui_element(text, 'specialization_item_list', [
        ('size = {x=524 y=148}', 'size = {x=524 y=185} # PUSSR: five rows, no scrolling')], where)
    # the buttons reach the right edge of the band (the author, 05.12.2026: the bottom line is as wide as the window)
    # The bottom line stands in the dark strip of the background picture between the orange row of the parks and
    # the frame at the bottom (PUSSR_sp_top_bg.dds, make_icons.py: the bevel under the orange row ends at row 280,
    # the frame begins at row 327): the button (34 points with the transparent edge, 30 visible) is 7 points lower
    # than before, so that the gap above it, from the orange row, and the gap below it, to the frame, are equal
    # (about 10 points); the text of the line stands 8 below the top of the button, as the glyphs of the button
    # text do (vanilla: 7; measured on the screenshot of the author 05.12.2026, the digits stood 1 point low).
    for element, old, new in (('open_scientist_roster', 'x = 380 y = 13', 'x = 385 y = 60'),
                              ('open_history_roster', 'x = 240 y = 13', 'x = 245 y = 60'),
                              ('owned_facilities', 'x = 30 y = 20', 'x = 30 y = 68'),
                              ('owned_facilities_amount', 'x = 150 y = 20', 'x = 207 y = 68')):  # the number stood on the word in Russian
        text = in_gui_element(text, element, [(f'position = {{ {old} }}', f'position = {{ {new} }} # PUSSR')], where)
    # The cards of the built complexes start below the whole block, under its frame. The top of the first card stands
    # exactly at the y of the window (measured on the screenshot of the author, 05.12.2026, with four complexes
    # built): with y = 312 (right while the list was empty) the cards covered the lower part of the buttons, whose
    # box ends at 320 now. The frame of the picture (rows 327-335, y 326-334 of the view) stays whole at y = 336;
    # the vanilla relation (the cards 5 points above the frame, so the frame is covered) would give 321.
    text = in_gui_element(text, 'program_list_window', [
        ('position = { x = 0 y=235 }', 'position = { x = 0 y=336 } # PUSSR: under the frame of the block')], where)
    return GUI_HEADER % ver + text


# ---------------------------------------------------------------- sprites (one set per look of the hero)
def look_icon(sprite, indent='\t\t'):
    """Decision icon that follows the look of the hero (country flags PUSSR_look_2 / PUSSR_look_3; male otherwise)."""
    out = []
    for n, look in ((2, 'female'), (3, 'robot')):
        out.append(f'{indent}icon = {{\n{indent}\tkey = GFX_decision_{sprite}_{look}\n'
                   f'{indent}\ttrigger = {{ ROOT = {{ has_country_flag = PUSSR_look_{n} }} }}\n{indent}}}')
    out.append(f'{indent}icon = {{\n{indent}\tkey = GFX_decision_{sprite}_male\n{indent}\ttrigger = {{\n'
               f'{indent}\t\tROOT = {{\n{indent}\t\t\tNOT = {{ has_country_flag = PUSSR_look_2 }}\n'
               f'{indent}\t\t\tNOT = {{ has_country_flag = PUSSR_look_3 }}\n{indent}\t\t}}\n{indent}\t}}\n{indent}}}')
    return '\n'.join(out).lstrip('\t')


def goal_sprite(name):
    """A focus icon and its shine: gfx/interface/goals/focus_<name>.dds"""
    tex = f'gfx/interface/goals/focus_{name}.dds'
    anim = ''.join(
        f'\t\tanimation = {{\n\t\t\tanimationmaskfile = "{tex}"\n'
        f'\t\t\tanimationtexturefile = "gfx/interface/goals/shine_overlay.dds"\n'
        f'\t\t\tanimationrotation = {rot}\n\t\t\tanimationlooping = no\n\t\t\tanimationtime = 0.75\n'
        f'\t\t\tanimationdelay = 0\n\t\t\tanimationblendmode = "add"\n\t\t\tanimationtype = "scrolling"\n'
        f'\t\t\tanimationrotationoffset = {{ x = 0.0 y = 0.0 }}\n'
        f'\t\t\tanimationtexturescale = {{ x = {sx} y = 1.0 }}\n\t\t}}\n'
        for rot, sx in (('-90.0', '2.0'), ('90.0', '1.0')))
    return (f'\tSpriteType = {{\n\t\tname = "GFX_focus_{name}"\n'
                 f'\t\ttexturefile = "{tex}"\n\t}}\n'
                 f'\tSpriteType = {{\n\t\tname = "GFX_focus_{name}_shine"\n'
                 f'\t\ttexturefile = "{tex}"\n\t\teffectFile = "gfx/FX/buttonstate.lua"\n{anim}'
                 f'\t\tlegacy_lazy_load = no\n\t}}')


def gen_gfx():
    """interface/*.gfx of the mod: every picture of the hero exists once per look."""
    head = OWN_HEADER.replace('_dev/src/PUSSR_zones.py', '_dev/src/PUSSR_identity.py (LOOKS)') + 'spriteTypes = {\n'
    portraits = [head, '\t# The hero: leader portrait and advisor card per look (pictures: _dev/make_portraits.py)']
    decisions = [head, '\t# Map icons of the opposition with the hero, per look (pictures: _dev/make_portraits.py):\n'
                       '\t# place_hq - HQ building + hero, opposition_state - red flag + hero, hq_marker - working HQ (grey)']
    goals = [head, '\t# Focus icon of "Development of Critical Theory" per look\n'
                   '\t# (approved pictures: _dev/src/PUSSR_art.py, CRITICAL_THEORY_ICONS)']
    for look in ID.LOOKS:
        goals.append(goal_sprite(f'PUSSR_critical_theory_{look}'))
    goals.append('	# The speaker on the rostrum (picture: _dev/make_icons.py)')
    goals.append(goal_sprite('PUSSR_denounce_personality_cult'))
    # the icons of the focuses: the list of _dev/src/PUSSR_art.py (the same list makes the textures, make_icons.py)
    goals.append('\t# The icons of the focuses, one picture each, the same with any set of the DLC (list: _dev/src/PUSSR_art.py)')
    for _, focus in ART.AUTHOR_FOCUS_ICONS + ART.FOCUS_ICONS:
        goals.append(goal_sprite(f'PUSSR_{focus}'))
    # the block of decisions "Comintern": its icon (the icon of the focus, _dev/make_icons.py) and its picture (114x101)
    decisions.append('\t# The block "Comintern" (pictures: _dev/make_icons.py)')
    decisions.append('\tspriteType = {\n\t\tname = "GFX_decision_category_PUSSR_comintern"\n'
                     '\t\ttexturefile = "gfx/interface/decisions/PUSSR_decision_category_comintern.dds"\n\t}')
    decisions.append('\tspriteType = {\n\t\tname = "GFX_decision_cat_picture_PUSSR_comintern"\n'
                     '\t\ttexturefile = "gfx/interface/decisions/PUSSR_decision_cat_picture_comintern.dds"\n\t}')
    decisions.append('\tspriteType = {\n\t\tname = "GFX_decision_PUSSR_terror_marker"\n'
                     '\t\ttexturefile = "gfx/interface/decisions/PUSSR_decision_terror_marker.dds"\n\t}')
    # the icons of the peoples on the map (pictures: _dev/make_icons.py, people_icons)
    for m in DP.MARKS:
        decisions.append(f'\tspriteType = {{\n\t\tname = "GFX_decision_PUSSR_people_{m}"\n'
                         f'\t\ttexturefile = "gfx/interface/decisions/PUSSR_decision_people_{m}.dds"\n\t}}')
    # the rivals of the Politburo elections as rulers (textures: APPROVED_ART, _dev/make_icons.py)
    for who in ('khrushchev', 'zhukov', 'rokossovsky', 'govorov'):
        portraits.append(f'\tspriteType = {{\n\t\tname = "GFX_portrait_PUSSR_ruler_{who}"\n'
                         f'\t\ttexturefile = "gfx/leaders/SOV/Portrait_PUSSR_ruler_{who}.dds"\n\t}}')
    for look in ID.LOOKS:
        portraits.append(f'\tspriteType = {{\n\t\tname = "GFX_portrait_PUSSR_hero_{look}"\n'
                         f'\t\ttexturefile = "gfx/leaders/SOV/Portrait_PUSSR_hero_{look}.dds"\n\t}}\n'
                         f'\tspriteType = {{\n\t\tname = "GFX_idea_PUSSR_hero_{look}"\n'
                         f'\t\ttexturefile = "gfx/interface/ideas/idea_PUSSR_hero_{look}.dds"\n\t}}')
        for icon in ('place_hq', 'opposition_state', 'hq_marker', 'opposition_marker'):
            decisions.append(f'\tspriteType = {{\n\t\tname = "GFX_decision_PUSSR_{icon}_{look}"\n'
                             f'\t\ttexturefile = "gfx/interface/decisions/PUSSR_decision_{icon}_{look}.dds"\n\t}}')
    identity = [head, '\t# Pieces of the look / alias windows (pictures: _dev/make_icons.py)',
                '\ttextSpriteType = {\n\t\tname = "GFX_PUSSR_key"\n\t\ttexturefile = "gfx/interface/PUSSR_key.dds"\n'
                '\t\tnoOfFrames = 1\n\t\teffectFile = "gfx/FX/buttonstate.lua"\n\t}',
                '\tspriteType = {\n\t\tname = "GFX_PUSSR_field"\n\t\ttexturefile = "gfx/interface/PUSSR_field.dds"\n'
                '\t\teffectFile = "gfx/FX/buttonstate.lua"\n\t}',
                '\tspriteType = {\n\t\tname = "GFX_PUSSR_field_active"\n'
                '\t\ttexturefile = "gfx/interface/PUSSR_field_active.dds"\n\t}',
                '\tspriteType = {\n\t\tname = "GFX_PUSSR_look_frame"\n'
                '\t\ttexturefile = "gfx/interface/PUSSR_look_frame.dds"\n\t}']
    # the icons of national spirits, laws, dynamic modifiers and modifiers of areas: the list MODIFIER_ICONS of
    # _dev/src/PUSSR_art.py (the same list makes the textures, make_icons.py, and names the ideas that use them)
    icons = [head.replace('_dev/src/PUSSR_zones.py', '_dev/src/PUSSR_art.py (MODIFIER_ICONS)'),
             '\t# 60x68 and 64x64: national spirits and laws (GFX_idea_PUSSR_*), 32x32: modifiers of areas (GFX_modifiers_PUSSR_*)']
    for _, name, size, *_keys in ART.MODIFIER_ICONS:
        icons.append(f'\tspriteType = {{\n\t\tname = "{ART.modifier_sprite(name, size)}"\n'
                     f'\t\ttexturefile = "{ART.modifier_texture(name, size)}"\n\t}}')
    return {'interface/PUSSR_portraits.gfx': '\n'.join(portraits) + '\n}\n',
            'interface/PUSSR_decisions.gfx': '\n'.join(decisions) + '\n}\n',
            'interface/PUSSR_goals.gfx': '\n'.join(goals) + '\n}\n',
            'interface/PUSSR_identity.gfx': '\n'.join(identity) + '\n}\n',
            'interface/PUSSR_modifier_icons.gfx': '\n'.join(icons) + '\n}\n'}


# ---------------------------------------------------------------- zones and macro-regions
def check_zones(game):
    """Every state the USSR owns in 1936 must be in exactly one zone and one macro-region."""
    sov = set()
    for p in glob.glob(os.path.join(game, 'history', 'states', '*.txt')):
        t = re.sub(r'#.*', '', read(p))
        hist = t[t.find('history'):]
        m = re.search(r'\d{4}\.\d+\.\d+\s*=\s*\{', hist)
        own = re.search(r'\bowner\s*=\s*([A-Z0-9]{3})', hist[:m.start()] if m else hist)
        if own and own.group(1) == 'SOV':
            sov.add(int(re.search(r'\bid\s*=\s*(\d+)', t).group(1)))
    for name, table in (('ZONES', Z.ZONES), ('MACRO_REGIONS', Z.MACRO_REGIONS)):
        flat = [i for v in table.values() for i in v]
        dup = sorted({i for i in flat if flat.count(i) > 1})
        if dup:
            raise SystemExit(f'PUSSR_zones.py: {name}: states listed twice: {dup}')
        if set(flat) != sov:
            raise SystemExit(f'PUSSR_zones.py: {name}: missing {sorted(sov - set(flat))}, unknown {sorted(set(flat) - sov)}')
    return len(sov)


def state_or(ids, indent='\t\t'):
    return '\n'.join(f'{indent}state = {i}' for i in sorted(ids))


def gen_triggers():
    out = [OWN_HEADER, '# All triggers below are STATE scope unless stated otherwise.\n']
    for z in ZONE_ORDER:
        w, pp, par = Z.ZONE_RULES[z]
        out.append(f'# {z.capitalize()} zone: weight {w}, recruitment costs {pp} political power and {par} paranoia '
                   f'({len(Z.ZONES[z])} states)\n'
                   f'PUSSR_is_{z}_zone_state = {{\n\tOR = {{\n{state_or(Z.ZONES[z])}\n\t}}\n}}\n')
    out.append('# Any state that takes part in the opposition mechanics (the 1936 territory of the USSR)\n'
               'PUSSR_is_zone_state = {\n\tOR = {\n' +
               '\n'.join(f'\t\tPUSSR_is_{z}_zone_state = yes' for z in ZONE_ORDER) + '\n\t}\n}\n')
    for m, ids in Z.MACRO_REGIONS.items():
        out.append(f'# Macro-region of Stalin\'s terror: {MACRO_NAMES[m]} ({len(ids)} states)\n'
                   f'PUSSR_is_macro_{m}_state = {{\n\tOR = {{\n{state_or(ids)}\n\t}}\n}}\n')
    out.append('# COUNTRY scope. Stalin\'s terror is running in one of the macro-regions (only one at a time)\n'
               'PUSSR_has_terror_mission = {\n\tOR = {\n' +
               '\n'.join(f'\t\thas_active_mission = PUSSR_terror_{m}' for m in Z.MACRO_REGIONS) + '\n\t}\n}\n')
    for name, macros in (('cold', COLD_MACROS), ('hot', HOT_MACROS)):
        ids = sorted(i for m in macros for i in Z.MACRO_REGIONS[m])
        rows = '\n'.join('\t\t\t' + ' '.join(str(i) for i in ids[k:k + 12]) for k in range(0, len(ids), 12))
        out.append(f'# COUNTRY scope. Focus 48: at least {CLIMATE_BATTALIONS} battalions stand in the {name} regions '
                   f'({", ".join(MACRO_NAMES[m] for m in macros)}; {len(ids)} states)\n'
                   f'PUSSR_{name}_regions_troops = {{\n\tnum_battalions_in_states = {{\n'
                   f'\t\tcount > {CLIMATE_BATTALIONS - 1}\n\t\tstates = {{\n{rows}\n\t\t}}\n\t}}\n}}\n')
    return '\n'.join(out)


def gen_effects():
    out = [OWN_HEADER]
    # zone weight of the state in scope -> temp variable pussr_w
    body = []
    for n, z in enumerate(ZONE_ORDER):
        kw = 'if' if n == 0 else 'else_if'
        body.append(f'\t{kw} = {{\n\t\tlimit = {{ PUSSR_is_{z}_zone_state = yes }}\n'
                    f'\t\tset_temp_variable = {{ pussr_w = {Z.ZONE_RULES[z][0]} }}\n\t}}')
    out.append('# STATE scope. Puts the zone weight of the state into the temp variable pussr_w (0 outside the zones)\n'
               'PUSSR_get_state_weight_effect = {\n\tset_temp_variable = { pussr_w = 0 }\n' + '\n'.join(body) + '\n}\n')
    # terror unlock
    body = []
    for n, m in enumerate(Z.MACRO_REGIONS):
        kw = 'if' if n == 0 else 'else_if'
        body.append(f'\t{kw} = {{\n\t\tlimit = {{ PUSSR_is_macro_{m}_state = yes }}\n'
                    f'\t\tSOV = {{ set_country_flag = PUSSR_terror_unlocked_{m} }}\n\t}}')
    out.append('# STATE scope. The opposition has started working in the macro-region of this state:\n'
               '# from now on Stalin may run his terror there (missions PUSSR_terror_<macro-region>)\n'
               'PUSSR_unlock_terror_in_macro_region_effect = {\n' + '\n'.join(body) + '\n}\n')
    # one random region joins the opposition: the highest zone available goes first
    body = []
    for n, z in enumerate(ZONE_ORDER):
        kw = 'if' if n == 0 else 'else_if'
        lim = f'PUSSR_is_{z}_zone_state = yes\n\t\t\t\tPUSSR_can_join_opposition = yes'
        body.append(f'\t{kw} = {{\n\t\tlimit = {{\n\t\t\tany_owned_state = {{\n\t\t\t\t{lim}\n\t\t\t}}\n\t\t}}\n'
                    f'\t\trandom_owned_state = {{\n\t\t\tlimit = {{\n\t\t\t\t{lim}\n\t\t\t}}\n'
                    f'\t\t\tPUSSR_join_opposition_effect = yes\n\t\t}}\n\t}}')
    out.append('# COUNTRY scope (SOV). One random region that borders the opposition territory and has not seen\n'
               '# Stalin\'s terror joins the opposition; regions of the highest zone available go first.\n'
               'PUSSR_add_one_random_region_effect = {\n' + '\n'.join(body) + '\n}\n')
    return '\n'.join(out)


def gen_scripted_loc():
    out = [OWN_HEADER, '# STATE scope: [FROM.GetPUSSRMacroRegion] - the macro-region the state belongs to',
           'defined_text = {', '\tname = GetPUSSRMacroRegion']
    for m in Z.MACRO_REGIONS:
        out.append(f'\ttext = {{\n\t\ttrigger = {{ PUSSR_is_macro_{m}_state = yes }}\n'
                   f'\t\tlocalization_key = PUSSR_macro_{m}\n\t}}')
    out.append('\ttext = {\n\t\tlocalization_key = PUSSR_macro_none\n\t}\n}\n')
    # Focus 48: the soldiers that stand in the cold / hot regions now, in thousands, rounded DOWN to ten (a battalion is
    # about a thousand men; the trigger counts battalions, the author, 9 December, 00-3 and 00-4): the tooltip of the
    # condition shows "(now N thousand)"; rounded down so that the number never claims what is not there
    for name, macros in (('Cold', COLD_MACROS), ('Hot', HOT_MACROS)):
        ids = sorted(i for m in macros for i in Z.MACRO_REGIONS[m])
        rows = '\n'.join('\t\t\t\t\t' + ' '.join(str(i) for i in ids[k:k + 12]) for k in range(0, len(ids), 12))
        out.append(f'# COUNTRY scope: [SOV.PUSSR_Get{name}TroopsNow] - thousands of soldiers in the {name.lower()} regions, '
                   f'rounded down to ten\ndefined_text = {{\n\tname = PUSSR_Get{name}TroopsNow')
        for n in range(CLIMATE_BATTALIONS, 0, -10):
            out.append(f'\ttext = {{\n\t\ttrigger = {{\n\t\t\tnum_battalions_in_states = {{\n\t\t\t\tcount > {n - 1}\n'
                       f'\t\t\t\tstates = {{\n{rows}\n\t\t\t\t}}\n\t\t\t}}\n\t\t}}\n'
                       f'\t\tlocalization_key = PUSSR_troops_k_{n}\n\t}}')
        out.append('\ttext = {\n\t\tlocalization_key = PUSSR_troops_k_0\n\t}\n}\n')
    return '\n'.join(out)


def gen_science_scripted_loc():
    """The texts of the ribbon of the technology parks (window of the experimental facilities): the progress a day,
    the line of every park of the list (LS.PARK_LINES lines, their texts are in PUSSR_loc_science.py) and "and N more".
    COUNTRY scope: [SOV.PUSSR_GetParkLine3]. The variables are set by PUSSR_parks_daily_effect."""
    head = OWN_HEADER.replace('_dev/src/PUSSR_zones.py', '_dev/src/PUSSR_loc_science.py (PARK_LINES)')

    def block(name, cases):
        out = ['defined_text = {', f'\tname = {name}']
        for trigger, key in cases:
            out.append('\ttext = {' + (f'\n\t\ttrigger = {{ {trigger} }}' if trigger else '') +
                       f'\n\t\tlocalization_key = {key}\n\t}}')
        out.append('}\n')
        return '\n'.join(out)

    out = [head,
           block('PUSSR_GetParksDay', [('check_variable = { PUSSR_sci_bt_day > 9.99 }', 'PUSSR_parks_day_big'),
                                       ('check_variable = { PUSSR_sci_bt_day > 0 }', 'PUSSR_parks_day_fmt'),
                                       ('', 'PUSSR_parks_day_none')]),
           block('PUSSR_GetParksSum', [('check_variable = { PUSSR_sci_bt_day > 0 }', 'PUSSR_parks_sum_have'),
                                       ('', 'PUSSR_parks_sum_none')]),
           block('PUSSR_GetParksMore', [('check_variable = { PUSSR_sci_bt_more > 0 }', 'PUSSR_parks_more'),
                                        ('', 'PUSSR_empty')])]
    for i in range(LS.PARK_LINES):
        out.append(block(f'PUSSR_GetParkLine{i}', [(f'check_variable = {{ PUSSR_park_states^num > {i} }}',
                                                    f'PUSSR_park_line_{i}'), ('', 'PUSSR_empty')]))
    return '\n'.join(out)


RECRUIT_TEMPLATE = '''
	# {Zone} zone: {pp} political power, 15 days, paranoia +{par}
	PUSSR_recruit_state_{zone} = {{
		# red flag + the hero (vanilla opposition state icon), following the look the player has chosen
		{icon}
		allowed = {{ original_tag = SOV }}

		state_target = yes
		on_map_mode = map_only # as the vanilla SOV_align_states_* decisions

		target_root_trigger = {{
			has_completed_focus = PUSSR_standard_party_exam
			has_variable = PUSSR_hq_state
			NOT = {{ has_country_flag = PUSSR_coup_started_flag }}
		}}

		# only the zone and the owner here: the game drops a running targeted decision as soon as its
		# target_trigger turns false, so the state's status lives in visible / available
		target_trigger = {{
			FROM = {{
				PUSSR_is_{zone}_zone_state = yes
				is_owned_by = ROOT
			}}
		}}

		visible = {{ # recruited regions carry no recruitment icon
			FROM = {{ PUSSR_show_recruitment_in_state = yes }}
		}}

		available = {{
			custom_trigger_tooltip = {{ # one region at a time (vanilla SOV_align_state_in_process)
				tooltip = PUSSR_one_recruitment_at_a_time_tt
				NOT = {{ has_country_flag = PUSSR_recruitment_in_progress_flag }}
			}}
			FROM = {{ PUSSR_recruit_available = yes }}
		}}

		highlight_states = {{ # for a line of the list only: on the map an icon outlines its own state (30.11.2026)
			highlight_states_trigger = {{ has_state_flag = PUSSR_opposition_state }}
			highlight_color_while_active = 1
			highlight_color_before_active = 1
		}}

		cost = {pp}
		days_remove = 15
		fire_only_once = no

		ai_will_do = {{ base = 100 }}

		complete_effect = {{
			FROM = {{
				set_state_flag = PUSSR_recruiting_state
				PUSSR_unlock_terror_in_macro_region_effect = yes
			}}
			set_country_flag = {{ flag = PUSSR_recruitment_in_progress_flag days = 15 value = 1 }}
			PUSSR_paranoia_plus_{par}_effect = yes
		}}

		remove_effect = {{
			custom_effect_tooltip = PUSSR_recruit_state_tt
			FROM = {{ PUSSR_join_opposition_effect = yes }}
			clr_country_flag = PUSSR_recruitment_in_progress_flag
			hidden_effect = {{ PUSSR_recalculate_support_effect = yes }} # hidden: it would list every region
		}}

		cancel_trigger = {{
			hidden_trigger = {{ FROM = {{ NOT = {{ is_owned_and_controlled_by = ROOT }} }} }}
		}}
		cancel_effect = {{
			FROM = {{ clr_state_flag = PUSSR_recruiting_state }}
			clr_country_flag = PUSSR_recruitment_in_progress_flag
		}}
	}}
'''

# Stalin's actions (the terror and his focuses): pointing at their line outlines the opposition territory (the author,
# 4 December). decision_view_only keeps the icons of the missions off the highlighted regions
OPPOSITION_HIGHLIGHT = '''\t\ton_map_mode = decision_view_only # PUSSR: the line only, no mission icons on the map
\t\thighlight_states = { # pointing at the line outlines the opposition territory
\t\t\thighlight_states_trigger = { has_state_flag = PUSSR_opposition_state }
\t\t\thighlight_color_while_active = 1
\t\t\thighlight_color_before_active = 1
\t\t}
'''

TERROR_TEMPLATE = '''
	# Stalin's terror in {Name} (copy of the vanilla crackdown timers: 45 days, then 10 days pause)
	PUSSR_terror_{macro} = {{
		priority = 10
		icon = generic_ignite_civil_war
		allowed = {{ original_tag = SOV }}

		available = {{
			hidden_trigger = {{ always = no }}
		}}

		is_good = no

		days_mission_timeout = 45
		days_re_enable = 10
		fire_only_once = no

		activation = {{
			has_completed_focus = PUSSR_standard_party_exam
			has_country_flag = PUSSR_terror_unlocked_{macro} # the opposition works in this macro-region
			NOT = {{ has_country_flag = PUSSR_coup_started_flag }}
			NOT = {{ PUSSR_has_terror_mission = yes }} # only one at a time
			any_owned_state = {{
				PUSSR_is_macro_{macro}_state = yes
				PUSSR_is_free_state = yes
			}}
		}}

		visible = {{
			hidden_trigger = {{ # hidden: nothing to list under "will be cancelled if"
				NOT = {{ has_country_flag = PUSSR_coup_started_flag }}
				any_owned_state = {{
					PUSSR_is_macro_{macro}_state = yes
					PUSSR_is_free_state = yes
				}}
			}}
		}}
		cancel_if_not_visible = yes

{highlight}

		timeout_effect = {{
			custom_effect_tooltip = PUSSR_terror_{macro}_tt
			hidden_effect = {{
				random_owned_state = {{
					limit = {{
						PUSSR_is_macro_{macro}_state = yes
						PUSSR_is_free_state = yes
					}}
					set_state_flag = PUSSR_terror_state
				}}
			}}
			SOV_opposition_support_low_decrease_effect = yes # vanilla: popular support -1
			hidden_effect = {{ PUSSR_recalculate_support_effect = yes }}
		}}
	}}
'''

MARKERS = '''
	### Map markers: they only put an icon on the map. They can be taken and do nothing - the game draws the icon of
	### a decision that cannot be taken without its colours, the check and the cross with it (the author, 18.12.2026)

	# The working headquarters: one icon on the map, nothing in the decision list. Its highlight holds the region of
	# the headquarters only: with several regions the game puts the icon on a random one of them (tested on
	# 3 December). The whole territory is outlined by hovering the lines of the category (PUSSR_decisions.txt).
	PUSSR_hq_marker = {
		PUSSR_HQ_MARKER_ICON
		allowed = { original_tag = SOV }

		on_map_mode = map_only

		visible = {
			has_variable = PUSSR_hq_state
			NOT = { has_country_flag = PUSSR_coup_started_flag }
		}

		available = {
			custom_trigger_tooltip = {
				tooltip = PUSSR_hq_marker_tt
				always = yes
			}
		}

		highlight_states = {
			highlight_state_targets = { state = var:PUSSR_hq_state }
			highlight_color_while_active = 1
			highlight_color_before_active = 1
		}

		cost = 0
		fire_only_once = no
		ai_will_do = { base = 0 }
	}

	# A state of the opposition (the author, 18.12.2026): the grey "flag + hero" with a green check, as the vanilla
	# SOV_align_states_* keep an icon on every aligned state. The state of the headquarters has its own marker
	PUSSR_opposition_marker = {
		PUSSR_OPPOSITION_MARKER_ICON
		allowed = { original_tag = SOV }

		state_target = yes
		on_map_mode = map_only

		target_root_trigger = {
			has_completed_focus = PUSSR_standard_party_exam
			NOT = { has_country_flag = PUSSR_coup_started_flag }
		}
		target_trigger = {
			FROM = {
				PUSSR_is_zone_state = yes
				is_owned_by = ROOT
			}
		}

		visible = {
			FROM = {
				has_state_flag = PUSSR_opposition_state
				NOT = { has_state_flag = PUSSR_hq_state }
			}
		}

		available = {
			custom_trigger_tooltip = {
				tooltip = PUSSR_opposition_marker_tt
				always = yes
			}
		}

		cost = 0
		fire_only_once = no
		ai_will_do = { base = 0 }
	}

	# A region hit by Stalin's terror: the vanilla "flag + Stalin" icon, grey and crossed out (18.12.2026)
	PUSSR_terror_marker = {
		icon = PUSSR_terror_marker
		allowed = { original_tag = SOV }

		state_target = yes
		on_map_mode = map_only

		target_root_trigger = {
			has_completed_focus = PUSSR_standard_party_exam
			NOT = { has_country_flag = PUSSR_coup_started_flag }
		}
		target_trigger = {
			FROM = {
				PUSSR_is_zone_state = yes
				is_owned_by = ROOT
			}
		}

		visible = {
			FROM = { has_state_flag = PUSSR_terror_state }
		}

		available = {
			custom_trigger_tooltip = {
				tooltip = PUSSR_terror_marker_tt
				always = yes
			}
		}

		highlight_states = {
			highlight_states_trigger = { has_state_flag = PUSSR_terror_state }
			highlight_color_while_active = 1
			highlight_color_before_active = 1
		}

		cost = 0
		fire_only_once = no
		ai_will_do = { base = 0 }
	}
'''


def gen_stalin_missions(text):
    """Copies of the vanilla 'Doing Stalin's focuses' missions for our decision category."""
    nodes = scan_blocks(text)
    cat = [x for x in nodes if x[0] == 'SOV_soviet_civil_war_dec_cat' and x[4] == 0]
    if not cat:
        raise SystemExit('decisions/SOV.txt: SOV_soviet_civil_war_dec_cat not found - vanilla changed?')
    kids = {x[0]: x for x in children(nodes, cat[0])}
    out, calls = [], 0
    for name in STALIN_MISSIONS:
        if name not in kids:
            raise SystemExit(f'decisions/SOV.txt: mission {name} not found - vanilla changed?')
        b = kids[name]
        body = text[b[1]:b[3] + 1].replace(name, stalin_mission_id(name), 1)  # the block key only
        if VANILLA_DISPATCHER in body:  # every mission but the last one calls the dispatcher for the next
            calls += 1
        body = body.replace(VANILLA_DISPATCHER, OUR_DISPATCHER)
        # hidden: the player must not see raw conditions under "will be cancelled if"
        marker = 'visible = {'
        at = body.find(marker)
        if at < 0:
            raise SystemExit(f'decisions/SOV.txt: {name} has no "visible" block - vanilla changed?')
        if 'highlight_states' in body or 'on_map_mode' in body:
            raise SystemExit(f'decisions/SOV.txt: {name} has a map highlight of its own - vanilla changed, review build.py')
        body = body[:at] + OPPOSITION_HIGHLIGHT.lstrip('\t') + '\n\t\t' + body[at:]
        at = body.find(marker) + len(marker)
        body = (body[:at] + '\n\t\t\thidden_trigger = { NOT = { has_country_flag = PUSSR_coup_started_flag } } # PUSSR'
                + body[at:])
        if name in TRIALS:
            # the defendants are in exile: Stalin still finishes his focus, but there is nobody to try
            flag, event = TRIALS[name]
            instead = TRIAL_INSTEAD.format(event=event)
            s = body.find('#HISTORICAL')
            m = re.search(r'custom_effect_tooltip = SOV_trigger_\w+_moscow_trial_tt[^\n]*\n', body)
            if s < 0 or not m or m.start() < s:
                raise SystemExit(f'decisions/SOV.txt: {name}: trial block not found - vanilla changed?')
            inner = body[s:m.end()].rstrip('\n').replace('\n', '\n\t')
            body = (body[:s] + f'if = {{ # PUSSR: the trial only happens while the defendants are within reach\n'
                    f'\t\t\t\tlimit = {{ NOT = {{ has_country_flag = {flag} }} }}\n\t\t\t\t{inner}\n\t\t\t}}\n'
                    f'\t\t\telse = {{\n\t\t\t\t{instead}\n\t\t\t}}\n' + body[m.end():])
        out.append('\n\t# vanilla ' + name + '\n\t' + body)
    if calls != len(STALIN_MISSIONS) - 1:
        raise SystemExit(f'decisions/SOV.txt: {len(STALIN_MISSIONS) - 1} missions should call the dispatcher, '
                         f'found {calls} - vanilla changed?')
    return '\n'.join(out)


def gen_decisions(vanilla_decisions):
    out = [OWN_HEADER, 'PUSSR_opposition_category = {']
    out.append('\n\t### Recruitment of regions (focus "Standard party exam"), built like the vanilla SOV_align_states_*')
    for z in ZONE_ORDER:
        w, pp, par = Z.ZONE_RULES[z]
        out.append(RECRUIT_TEMPLATE.format(zone=z, Zone=z.capitalize(), pp=pp, par=par,
                                           icon=look_icon('PUSSR_opposition_state')).rstrip('\n'))
    out.append('\n\t### Stalin\'s terror: only in the macro-regions where the opposition has started working')
    for m in Z.MACRO_REGIONS:
        out.append(TERROR_TEMPLATE.format(macro=m, Name=MACRO_NAMES[m],
                                          highlight=OPPOSITION_HIGHLIGHT.rstrip('\n')).rstrip('\n'))
    out.append(MARKERS.rstrip('\n').replace('PUSSR_HQ_MARKER_ICON', look_icon('PUSSR_hq_marker'))
               .replace('PUSSR_OPPOSITION_MARKER_ICON', look_icon('PUSSR_opposition_marker')))
    out.append("\n\t### Stalin's own focuses as timed missions: copied from the vanilla category\n"
               "\t### SOV_soviet_civil_war_dec_cat by build.py (see STALIN_MISSIONS); dispatcher event pussr.5")
    out.append(gen_stalin_missions(vanilla_decisions))
    out.append('}\n')
    return '\n'.join(out)


# ---------------------------------------------------------------- the campaign of the regions (social direction)
# The branches of the random purges whose event names a person in its title (a unit_leader_event): in the tooltip of an
# inspection they would print the accused of an event still open, so they are a line of ours and a hidden effect
NAMED_PURGES = {
    'SOV_regular_purge_general_accused_effect': 'PUSSR_inspection_general_accused_tt',
    'SOV_regular_purge_general_accuses_general_effect': 'PUSSR_inspection_general_accuses_tt',
    'SOV_trigger_regular_purge_admiral_accused_effect': 'PUSSR_inspection_admiral_accused_tt',
}
INSPECTION_AREAS = {'administration': 3, 'army': 4, 'navy': 3, 'airforce': 2}  # area: branches of its random list


def gen_inspection_effects(vanilla, ver):
    """PUSSR_inspection_pick_<area>_effect: the vanilla SOV_pick_regular_purge_<area>_type_effect with the same weights
    and modifiers, so the tooltip of an inspection shows the events and their chances as the game counts them."""
    nodes = {x[0]: x for x in scan_blocks(vanilla) if x[4] == 0}
    out = [VANILLA_HEADER.format(ver=ver)]
    for area, branches in INSPECTION_AREAS.items():
        name = f'SOV_pick_regular_purge_{area}_type_effect'
        if name not in nodes:
            raise SystemExit(f'SOV_scripted_effects.txt: {name} not found - vanilla changed?')
        block = vanilla[nodes[name][1]:nodes[name][3] + 1]
        calls = re.findall(r'\b(SOV_\w*purge\w*_effect) = yes', block)
        if len(calls) != branches:
            raise SystemExit(f'{name}: {len(calls)} purges, expected {branches} - vanilla changed?')
        for call in calls:
            body = vanilla[nodes[call][1]:nodes[call][3] + 1]
            if ('unit_leader_event' in body) != (call in NAMED_PURGES):
                raise SystemExit(f'{call}: an event of a person and NAMED_PURGES of build.py disagree - vanilla changed?')
            if call in NAMED_PURGES:
                block = re.sub(r'(?m)^(\t+)%s = yes' % call,
                               lambda m: f'{m.group(1)}custom_effect_tooltip = {NAMED_PURGES[call]}\n'
                                         f'{m.group(1)}hidden_effect = {{ {call} = yes }}', block)
        out.append(block.replace(name, f'PUSSR_inspection_pick_{area}_effect', 1))
    return '\n\n'.join(out) + '\n'


def gen_social_effects(vanilla_decisions, ver):
    """PUSSR_propaganda_halve_top_effect, the end of "The Politburo Answers the Requests of the Regions" (Boris, 18
    December 2026): the three most expensive campaigns of the agitprop window are halved, never below 15; when more than
    three share the highest price, all of them; a tie at the third place takes all of that price. The campaigns are the
    24 of vanilla (their cost variables, read from the game) and our three."""
    cat = [n for n in scan_blocks(vanilla_decisions) if n[0] == 'SOV_propaganda_campaigns' and n[4] == 0]
    if len(cat) != 1:
        raise SystemExit(f'decisions/SOV.txt: SOV_propaganda_campaigns found {len(cat)} times - vanilla changed?')
    costs = re.findall(r'(?m)^[ \t]*cost = (SOV_propaganda_\w+_cost)\b', vanilla_decisions[cat[0][2]:cat[0][3]])
    if len(costs) != 24 or len(set(costs)) != 24:
        raise SystemExit(f'decisions/SOV.txt: {len(costs)} campaigns with a cost variable, expected 24 - vanilla '
                         f'changed, review gen_social_effects in build.py')
    costs += [f'{key}_cost' for key in PARTY_CAMPAIGNS.values()]
    out = [VANILLA_HEADER.format(ver=ver),
           '# The prices of the campaigns: 15, doubled after every run. The floor is 15.',
           'PUSSR_propaganda_halve_top_effect = {',
           '\t# the three highest prices, ties counted (t_pc_1 >= t_pc_2 >= t_pc_3, from the floor 15)',
           '\tset_temp_variable = { t_pc_1 = 15 }',
           '\tset_temp_variable = { t_pc_2 = 15 }',
           '\tset_temp_variable = { t_pc_3 = 15 }']
    for v in costs:
        out += ['\tif = {',
                '\t\tlimit = { check_variable = { %s > t_pc_1 } }' % v,
                '\t\tset_temp_variable = { t_pc_3 = t_pc_2 }',
                '\t\tset_temp_variable = { t_pc_2 = t_pc_1 }',
                '\t\tset_temp_variable = { t_pc_1 = %s }' % v,
                '\t}',
                '\telse_if = {',
                '\t\tlimit = { check_variable = { %s > t_pc_2 } }' % v,
                '\t\tset_temp_variable = { t_pc_3 = t_pc_2 }',
                '\t\tset_temp_variable = { t_pc_2 = %s }' % v,
                '\t}',
                '\telse_if = {',
                '\t\tlimit = { check_variable = { %s > t_pc_3 } }' % v,
                '\t\tset_temp_variable = { t_pc_3 = %s }' % v,
                '\t}']
    out.append('\t# every campaign at the third price or above is halved, never below 15')
    for v in costs:
        out += ['\tif = {',
                '\t\tlimit = {',
                '\t\t\tcheck_variable = { %s > 15 }' % v,
                '\t\t\tNOT = { check_variable = { %s < t_pc_3 } }' % v,
                '\t\t}',
                '\t\tdivide_variable = { %s = 2 }' % v,
                '\t\tclamp_variable = { var = %s min = 15 }' % v,
                '\t}']
    out.append('}')
    return '\n'.join(out) + '\n'


# ---------------------------------------------------------------- texts of the game itself
# "Central Asia", never "Middle Asia" (the author, 10 December): the Russian texts of vanilla that say "Средняя Азия"
# are written again with that word changed; a file in a folder "replace" overrides the keys of the game
CENTRAL_ASIA = {'Средняя': 'Центральная', 'Средней': 'Центральной', 'Среднюю': 'Центральную', 'Среднею': 'Центральною'}
CENTRAL_ASIA_RE = re.compile(r'(?:%s)(?= Ази)' % '|'.join(CENTRAL_ASIA))
CENTRAL_ASIA_KEYS = {'SOV_into_central_asia', 'SOV_into_central_asia_desc', 'NSB_soviet_foreign_politics_events.270.desc',
                     'AFG_develop_central_asia_category', 'PER_intervene_in_central_asia_desc'}
RU_FIXES = 'localisation/russian/replace/PUSSR_vanilla_fixes_l_russian.yml'


def gen_ru_loc_fixes(game, ver):
    found = {}
    for p in sorted(glob.glob(os.path.join(game, 'localisation', 'russian', '**', '*_l_russian.yml'), recursive=True)):
        for line in read(p).splitlines():
            m = re.match(r'\s*([A-Za-z0-9_.\-]+):(\d*)\s*"(.*)"\s*(?:#.*)?$', line)
            if m and CENTRAL_ASIA_RE.search(m[3]):
                found[m[1]] = f' {m[1]}:{m[2]} "{CENTRAL_ASIA_RE.sub(lambda w: CENTRAL_ASIA[w[0]], m[3])}"'
    if set(found) != CENTRAL_ASIA_KEYS:
        raise SystemExit(f'"Средняя Азия": the keys of the game changed (new {sorted(set(found) - CENTRAL_ASIA_KEYS)}, '
                         f'gone {sorted(CENTRAL_ASIA_KEYS - set(found))}) - review CENTRAL_ASIA_KEYS')
    for key, text in LSTART.REPLACE_VANILLA['russian'].items():  # the texts of the start direction (13 December 2026)
        found[key] = f' {key}: "{text}"'
    head = ['l_russian:', f' # GENERATED by progressive_ussr/_dev/build.py from vanilla HOI4 {ver} - do not edit by hand']
    return '\n'.join(head + [found[k] for k in sorted(found)]) + '\n'


EN_FIXES = 'localisation/english/replace/PUSSR_vanilla_fixes_l_english.yml'


def gen_en_loc_fixes(ver):
    """The English texts of the game that the mod writes again (a file in a folder "replace" overrides the keys of the game)."""
    head = ['l_english:', f' # GENERATED by progressive_ussr/_dev/build.py from vanilla HOI4 {ver} - do not edit by hand']
    return '\n'.join(head + [f' {k}: "{v}"' for k, v in sorted(LSTART.REPLACE_VANILLA['english'].items())]) + '\n'


def gen_lang_loc_fixes(lang, ver):
    """The same texts of the game in another language that the mod has started (translate.py): the translation, or the English
    text until there is one. Without this file the screen of 1939 would show the vanilla text of that language, which tells
    about the Soviet Union of Stalin and about Spain of the civil war (14.12.2026). A quote in a text is escaped."""
    import translate as TR
    text = TR.texts(lang)
    head = [f'l_{lang}:', f' # GENERATED by progressive_ussr/_dev/build.py from vanilla HOI4 {ver} and _dev/src/lang/{lang} - do not edit by hand']
    return '\n'.join(head + [' %s: "%s"' % (k, re.sub(r'(?<!\\)"', r'\\"', text[k]))
                             for k in sorted(LSTART.REPLACE_VANILLA['english'])]) + '\n'


# ---------------------------------------------------------------- main
def read(p):
    with open(p, encoding='utf-8-sig') as fh:
        return fh.read()


def has_bom(p):
    with open(p, 'rb') as fh:
        return fh.read(3) == b'\xef\xbb\xbf'


def write(p, s, bom):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    s = s.replace('\ufeff', '')
    with open(p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n') as fh:
        fh.write(s)


def check_orphan_overrides(written):
    """A file made from vanilla that build.py no longer makes stays in the mod and keeps overriding the game
    (the technologies of the tab "Electronics", 18 December 2026): stop the build."""
    mark = 'GENERATED by progressive_ussr/_dev/build.py from vanilla'
    for folder in ('common', 'events', 'history', 'interface'):
        for path in glob.glob(os.path.join(MOD, folder, '**', '*.*'), recursive=True):
            rel = os.path.relpath(path, MOD).replace(os.sep, '/')
            if rel.endswith(('.txt', '.gui', '.gfx')) and rel not in written and mark in read(path)[:300]:
                raise SystemExit(f'{rel}: made from vanilla before, build.py does not make it now - delete the file')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--game', default=DEFAULT_GAME)
    a = ap.parse_args()
    with open(os.path.join(a.game, 'launcher-settings.json'), encoding='utf-8') as fh:
        ver = json.load(fh)['rawVersion']

    n_states = check_zones(a.game)

    # one focus source per direction: PUSSR_focuses.txt first (it holds the root), then PUSSR_focuses_<direction>.txt
    focus_src = '\n'.join(read(p).rstrip() for p in sorted(glob.glob(os.path.join(HERE, 'src', 'PUSSR_focuses*.txt'))))
    patches = [  # one vanilla file - one patch function
        ('common/national_focus/soviet.txt', lambda t: patch_soviet_focus(t, ver)),
        ('common/national_focus/spain.txt', lambda t: patch_spain_focus(t, ver)),
        ('common/national_focus/norway.txt', lambda t: patch_norway_focus(t, ver)),
        ('common/national_focus/poland.txt', lambda t: patch_poland_focus(t, ver)),
        ('common/scripted_localisation/AAT_Norway_scripted_loc.txt', lambda t: patch_norway_scripted_loc(t, ver)),
        ('events/LAR_Spain.txt', lambda t: patch_spain_events(t, ver)),
        ('events/LAR_occupation.txt', lambda t: patch_lar_occupation(t, ver)),
        ('common/on_actions/13_goe_on_actions.txt', lambda t: patch_goe_on_actions(t, ver)),
        ('common/scripted_effects/SOV_scripted_effects.txt', lambda t: patch_scripted_effects(t, ver)),
        ('history/countries/SOV - Soviet union.txt', lambda t: patch_history(t, ver)),
        ('history/countries/SPR - Spain.txt', lambda t: patch_history_spr(t, ver)),
        ('history/countries/EST - Estonia.txt', lambda t: patch_history_baltic(t, ver, 'EST')),
        ('history/countries/LAT - Latvia.txt', lambda t: patch_history_baltic(t, ver, 'LAT')),
        ('history/countries/LIT - Lithuania.txt', lambda t: patch_history_baltic(t, ver, 'LIT')),
        ('interface/nationalfocusview.gui', lambda t: patch_focus_gui(t, ver)),
        ('common/characters/SOV.txt', lambda t: patch_characters(t, ver)),
        ('common/characters/POL.txt', lambda t: patch_characters_pol(t, ver)),
        ('interface/countryconstructionsview.gui', lambda t: patch_construction_gui(t, ver)),
        ('common/decisions/SOV.txt', lambda t: patch_decisions_sov(t, ver)),
        ('common/decisions/categories/SOV_decision_categories.txt', lambda t: patch_sov_decision_categories(t, ver)),
        ('common/scripted_triggers/diplomacy_scripted_triggers.txt', lambda t: patch_diplomacy_triggers(t, ver)),
        ('common/scripted_localisation/NSB_soviet_scripted_loc.txt', lambda t: patch_nsb_soviet_scripted_loc(t, ver)),
        ('interface/special_projects/scientist_roster.gui', lambda t: patch_scientist_roster_gui(t, ver)),
        ('interface/special_projects/facility_roster.gui', lambda t: patch_facility_roster_gui(t, ver)),
        ('common/ideas/SOV.txt', lambda t: patch_ideas_sov(t, ver)),
        ('common/ideas/_economic.txt', lambda t: patch_trade_laws(t, ver)),
        ('common/military_industrial_organization/organizations/SOV_organization.txt',
         lambda t: patch_sov_mio(t, ver)),
        ('common/dynamic_modifiers/0_dynamic_modifiers.txt', lambda t: patch_dynamic_modifiers(t, ver)),
        ('common/technologies/industry.txt', lambda t: patch_technologies(t, ver, 'industry.txt')),
        ('interface/countrystateview.gfx', lambda t: patch_state_view_gfx(t, ver)),
        ('events/NSB_Soviet.txt', lambda t: patch_nsb_soviet_events(t, ver)),
        ('common/bookmarks/the_gathering_storm.txt', lambda t: patch_bookmark_1936(t, ver)),
        ('common/bookmarks/blitzkrieg.txt', lambda t: patch_bookmark_1939(t, ver)),
        ('history/units/SOV_1939_nsb.txt', lambda t: strip_oob_production(t, ver)),
        ('history/units/SOV_1939_air_bba.txt', lambda t: strip_oob_production(t, ver)),
        ('history/units/SOV_1939_naval_mtg.txt', lambda t: strip_oob_production(t, ver)),
        ('interface/menubar.gfx', lambda t: patch_menubar_gfx(t, ver)),
        ('interface/frontendmainviewbg.gfx', lambda t: patch_frontend_bg(t, ver, ['load_5'])),
        ('interface/frontendmainviewbg_basic.gfx', lambda t: patch_frontend_bg(t, ver, ['load_5', 'load_5_small'])),
    ]
    # the vanilla ideas of other countries that the USSR gets: only the pictures (MODIFIER_ICONS, group foreign)
    patches += [(rel, lambda t, rel=rel, keys=keys: patch_foreign_ideas(t, ver, rel, keys))
                for rel, keys in sorted(foreign_icon_files().items())]
    hidden = set()
    for rel, patch in patches:
        src = os.path.join(a.game, rel)
        copy = os.path.join(HERE, 'vanilla', ver, rel)  # keep pristine vanilla copies for this game version
        if not os.path.exists(copy):
            os.makedirs(os.path.dirname(copy), exist_ok=True)
            shutil.copyfile(src, copy)
        out = patch(read(src))
        if isinstance(out, tuple):
            out, hidden = out
        write(os.path.join(MOD, rel), out, has_bom(src))
        if not rel.endswith(('.gui', '.gfx')):
            parse(read(os.path.join(MOD, rel)))
        if has_bom(os.path.join(MOD, rel)) != has_bom(src):
            raise SystemExit(f'BOM mismatch in {rel}')

    own = {'common/scripted_triggers/PUSSR_generated_triggers.txt': gen_triggers(),
           'common/scripted_effects/PUSSR_generated_effects.txt': gen_effects(),
           'common/scripted_localisation/PUSSR_generated_scripted_loc.txt': gen_scripted_loc(),
           'common/scripted_localisation/PUSSR_science_generated_scripted_loc.txt': gen_science_scripted_loc(),
           'common/decisions/PUSSR_generated_decisions.txt': gen_decisions(
               read(os.path.join(a.game, 'common', 'decisions', 'SOV.txt')))}
    own[OUR_TREE_FILE], tree_x = gen_focus_tree(focus_src, read(os.path.join(a.game, 'common', 'national_focus', 'soviet.txt')))
    own['common/scripted_localisation/PUSSR_generated_name_loc.txt'] = ID.gen_name_scripted_loc()
    own['common/scripted_effects/PUSSR_start_generated_effects.txt'] = gen_start_effects()
    own['common/scripted_effects/PUSSR_social_generated_effects.txt'] = gen_social_effects(
        read(os.path.join(a.game, 'common', 'decisions', 'SOV.txt')), ver)
    own['common/scripted_effects/PUSSR_inspection_generated_effects.txt'] = gen_inspection_effects(
        read(os.path.join(a.game, 'common', 'scripted_effects', 'SOV_scripted_effects.txt')), ver)
    own['common/scripted_effects/PUSSR_identity_generated_effects.txt'] = ID.gen_identity_effects()
    own['common/scripted_guis/PUSSR_identity_scripted_gui.txt'] = ID.gen_scripted_gui()
    # the blocks of decisions of the slots of the tab "Comintern" (_dev/src/PUSSR_diplomacy.py)
    own['common/decisions/PUSSR_diplomacy_generated_decisions.txt'] = DP.gen_decisions()
    own['common/decisions/categories/PUSSR_diplomacy_generated_decision_categories.txt'] = DP.gen_categories()
    own['common/scripted_guis/PUSSR_diplomacy_generated_scripted_gui.txt'] = DP.gen_scripted_gui()
    own['common/scripted_effects/PUSSR_diplomacy_generated_effects.txt'] = DP.gen_effects()
    # the manifest "Communist Hegemony": the score of the countries and the opinion modifiers +1...+50
    own['common/scripted_effects/PUSSR_diplomacy_score_generated_effects.txt'] = SC.gen_count(a.game)
    own['common/scripted_guis/PUSSR_diplomacy_score_generated_scripted_gui.txt'] = SC.gen_scripted_gui()
    own['common/scripted_effects/PUSSR_diplomacy_score_names_generated_effects.txt'] = SC.gen_names(a.game)
    own['common/scripted_localisation/PUSSR_diplomacy_score_generated_loc.txt'] = SC.gen_scripted_loc()
    own['common/opinion_modifiers/PUSSR_diplomacy_generated_opinion_modifiers.txt'] = DP.gen_opinion_modifiers()
    # "Transfer a State": the alphabet of the states and the keyboard of the search (_dev/src/PUSSR_state_names.py)
    own['common/scripted_effects/PUSSR_diplomacy_state_names_generated_effects.txt'] = SN.gen_effects(a.game)
    own['common/scripted_guis/PUSSR_diplomacy_search_generated_scripted_gui.txt'] = SN.gen_scripted_gui()
    own['common/scripted_localisation/PUSSR_diplomacy_search_generated_loc.txt'] = SN.gen_scripted_loc()
    for rel, text in own.items():
        write(os.path.join(MOD, rel), text, False)
        parse(read(os.path.join(MOD, rel)))
    # names that effects read as variables, for multiplayer (a list of words, not script: not parsed)
    write(os.path.join(MOD, 'common', 'synchronized_dynamic_tokens', 'PUSSR_tokens.txt'), SC.gen_tokens(a.game), False)
    check_orphan_overrides({rel for rel, _ in patches} | set(own))
    write(os.path.join(MOD, 'interface', 'PUSSR_identity.gui'), ID.gen_gui(), False)
    write(os.path.join(MOD, 'interface', 'PUSSR_diplomacy_generated.gui'), DP.gen_gui(), False)
    write(os.path.join(MOD, 'interface', 'PUSSR_diplomacy_score_generated.gui'), SC.gen_gui(), False)
    write(os.path.join(MOD, 'interface', 'PUSSR_diplomacy_search_generated.gui'), SN.gen_gui(), False)
    for rel, text in gen_gfx().items():
        write(os.path.join(MOD, rel), text, False)
    for rel, text in gen_backgrounds().items():
        write(os.path.join(MOD, rel), text, False)
    write(os.path.join(MOD, RU_FIXES), gen_ru_loc_fixes(a.game, ver), True)  # a localisation file needs the BOM
    write(os.path.join(MOD, EN_FIXES), gen_en_loc_fixes(ver), True)
    import translate as TR  # the other languages of the game that have been started
    for lang in TR.started():
        write(os.path.join(MOD, 'localisation', lang, 'replace', f'PUSSR_vanilla_fixes_l_{lang}.yml'), gen_lang_loc_fixes(lang, ver), True)

    total =sum(Z.ZONE_RULES[z][0] * len(Z.ZONES[z]) for z in Z.ZONES)
    print(f'Built against vanilla {ver}. Hidden vanilla focuses (exile branch): {len(hidden)}')
    print(f'Our focus tree: the root in column {tree_x}, the window of continuous focuses at {CONT_POS}')
    print(f'Zones: {n_states} states, total weight {total}: ' +
          ', '.join(f'{z} {len(Z.ZONES[z])}x{Z.ZONE_RULES[z][0]}' for z in ZONE_ORDER))


if __name__ == '__main__':
    main()
