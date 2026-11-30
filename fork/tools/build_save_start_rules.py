#!/usr/bin/env python3
"""Generate the effects behind the "start with a save's progress" game rules (decision 0008).

Reads a plaintext HOI4 save and writes two local files that the game rules
fork_save_start_tech and fork_save_start_buildings use:

    common/scripted_effects/zz_fork_save_start_generated_effects.txt
    common/on_actions/zz_fork_save_start_generated_on_actions.txt

From the save, for one country (default GER):
- every researched technology, given with set_technology;
- every completed special project, completed with complete_special_project
  (only with the Gotterdammerung DLC, as in Kaiserreich's own scripts);
- for each state the country owns, the level of infrastructure, air_base,
  anti_air_building and radar_station. The effect raises a building to that
  level only where the state is owned by the country and the level is lower;
  it never lowers a building.

The two files are listed in .gitignore: they describe one campaign, and the
repository holds no campaign details. Without them the game rules do nothing.

Usage (from the repository root):
    python3 -I fork/tools/build_save_start_rules.py                     # ../../save games/KR1.hoi4, GER
    python3 -I fork/tools/build_save_start_rules.py --save PATH --tag GER
    python3 -I fork/tools/build_save_start_rules.py --dry-run           # print a summary only
Re-run after playing on, so the snapshot matches the latest save.
"""
import argparse
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DEFAULT_SAVE = os.path.join(ROOT, "..", "..", "save games", "KR1.hoi4")
EFFECTS = os.path.join(ROOT, "common", "scripted_effects", "zz_fork_save_start_generated_effects.txt")
ON_ACTIONS = os.path.join(ROOT, "common", "on_actions", "zz_fork_save_start_generated_on_actions.txt")
BUILDINGS = ("infrastructure", "air_base", "anti_air_building", "radar_station")
DLC = "Gotterdammerung"


def block_end(lines, i):
    """Index of the line that closes the block opened on line i."""
    depth = 0
    for j in range(i, len(lines)):
        depth += lines[j].count("{") - lines[j].count("}")
        if depth == 0:
            return j
    raise ValueError("unclosed block at line %d" % (i + 1))


def find_line(lines, pattern, start=0, end=None):
    rx = re.compile(pattern)
    for i in range(start, len(lines) if end is None else end):
        if rx.match(lines[i]):
            return i
    raise ValueError("not found: %s" % pattern)


def child_blocks(lines, start, end, indent):
    """(name, first, last) for every `name={` opened at the given tab depth inside [start, end]."""
    rx = re.compile(r"^\t{%d}([A-Za-z0-9_]+)=\{$" % indent)
    i = start
    while i <= end:
        m = rx.match(lines[i])
        if m:
            j = block_end(lines, i)
            yield m.group(1), i, j
            i = j + 1
        else:
            i += 1


def read_save(path, tag):
    with open(path, "rb") as fh:
        head = fh.read(7)
        if head != b"HOI4txt":
            sys.exit("%s is not a plaintext save (it starts with %r)" % (path, head))
        fh.seek(0)
        lines = fh.read().decode("utf-8", errors="replace").replace("\r", "").split("\n")
    date = re.search(r'"([^"]+)"', lines[find_line(lines, r"^date=")]).group(1)

    countries = find_line(lines, r"^countries=\{$")
    country = find_line(lines, r"^\t%s=\{$" % tag, countries)
    country_end = block_end(lines, country)

    tech = find_line(lines, r"^\t\ttechnology=\{$", country, country_end)
    techs_open = find_line(lines, r"^\t\t\ttechnologies=\{$", tech, block_end(lines, tech))
    techs = [name for name, _, _ in child_blocks(lines, techs_open + 1, block_end(lines, techs_open), 4)]

    projects = []
    try:
        program = find_line(lines, r"^\t\tprogram_status=\{$", country, country_end)
        pool = find_line(lines, r"^\t\t\t\tproject=\{$", program, block_end(lines, program))
        for name, a, b in child_blocks(lines, pool + 1, block_end(lines, pool), 5):
            if any(lines[k] == "\t\t\t\t\t\tcompleted=yes" for k in range(a, b + 1)):
                projects.append(name)
    except ValueError:
        pass  # no special projects in this save

    states_open = find_line(lines, r"^states=\{$")
    states_end = block_end(lines, states_open)
    states = []
    rx_state = re.compile(r"^\t(\d+)=\{$")
    i = states_open + 1
    while i < states_end:
        m = rx_state.match(lines[i])
        if not m:
            i += 1
            continue
        j = block_end(lines, i)
        body = lines[i:j + 1]
        if '\t\towner="%s"' % tag in body:
            levels = {}
            for b in BUILDINGS:
                for k, line in enumerate(body):
                    if line == "\t\t\t%s={" % b and body[k + 1].startswith("\t\t\t\tlevel="):
                        levels[b] = int(body[k + 1].split("=")[1])
                        break
            states.append((int(m.group(1)), levels))
        i = j + 1
    return date, techs, projects, states


def state_names():
    names = {}
    for f in os.listdir(os.path.join(ROOT, "history", "states")):
        m = re.match(r"^(\d+)\s*-\s*(.+)\.txt$", f)
        if m:
            names[int(m.group(1))] = m.group(2).encode("ascii", "replace").decode("ascii")
    return names


def write(path, text):
    with open(path, "wb") as fh:
        fh.write(text.replace("\n", "\r\n").encode("ascii"))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--save", default=DEFAULT_SAVE)
    ap.add_argument("--tag", default="GER")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    tag = args.tag

    date, techs, projects, states = read_save(args.save, tag)
    print("Save date %s, country %s" % (date, tag))
    print("  technologies: %d" % len(techs))
    print("  completed special projects: %d" % len(projects))
    print("  owned states: %d" % len(states))
    for b in BUILDINGS:
        print("  %s: %d levels in total" % (b, sum(lv.get(b, 0) for _, lv in states)))
    if args.dry_run:
        return 0

    names = state_names()
    head = ["# GENERATED by fork/tools/build_save_start_rules.py -- do not edit by hand.",
            "# Kaiserreich fork, decision 0008. Not in git: it describes one campaign.",
            "# Source: save dated %s, country %s." % (date, tag), ""]

    eff = head + ["# Country scope (%s)." % tag, "fork_save_start_apply_tech = {", "\tset_technology = {", "\t\tpopup = no"]
    eff += ["\t\t%s = 1" % t for t in techs]
    eff += ["\t}", "\tif = {", '\t\tlimit = { has_dlc = "%s" }' % DLC]
    for p in projects:
        eff += ["\t\tif = {",
                "\t\t\tlimit = { NOT = { is_special_project_completed = sp:%s } }" % p,
                "\t\t\tcomplete_special_project = {",
                "\t\t\t\tproject = sp:%s" % p,
                "\t\t\t\tshow_modifiers = no",
                "\t\t\t}",
                "\t\t}"]
    eff += ["\t}", "}", "",
            "# Country scope (%s): the engine rejects a scripted effect called with no scope." % tag,
            "# The states are addressed by id. Raises, never lowers, buildings in states %s owns." % tag,
            "fork_save_start_apply_buildings = {"]
    for sid, levels in sorted(states):
        wanted = [(b, levels[b]) for b in BUILDINGS if levels.get(b, 0) > 0]
        if not wanted:
            continue
        eff.append("\t%d = { #%s" % (sid, names.get(sid, "?")))
        for b, lv in wanted:
            eff += ["\t\tif = {",
                    "\t\t\tlimit = {",
                    "\t\t\t\tis_owned_by = %s" % tag,
                    "\t\t\t\t%s < %d" % (b, lv),
                    "\t\t\t}",
                    "\t\t\tset_building_level = {",
                    "\t\t\t\ttype = %s" % b,
                    "\t\t\t\tlevel = %d" % lv,
                    "\t\t\t}",
                    "\t\t}"]
        eff.append("\t}")
    eff += ["}", ""]

    ona = head + [
        "on_actions = {",
        "\t# Not run on a specific country. The flags stop a second run.",
        "\ton_startup = {",
        "\t\teffect = {",
        "\t\t\tif = {",
        "\t\t\t\tlimit = {",
        "\t\t\t\t\thas_game_rule = { rule = fork_save_start_tech option = FORK_SAVE_START_ON }",
        "\t\t\t\t\tNOT = { has_global_flag = fork_save_start_tech_applied }",
        "\t\t\t\t\tcountry_exists = %s" % tag,
        "\t\t\t\t}",
        "\t\t\t\tset_global_flag = fork_save_start_tech_applied",
        "\t\t\t\t%s = { fork_save_start_apply_tech = yes }" % tag,
        "\t\t\t}",
        "\t\t\tif = {",
        "\t\t\t\tlimit = {",
        "\t\t\t\t\thas_game_rule = { rule = fork_save_start_buildings option = FORK_SAVE_START_ON }",
        "\t\t\t\t\tNOT = { has_global_flag = fork_save_start_buildings_applied }",
        "\t\t\t\t\tcountry_exists = %s" % tag,
        "\t\t\t\t}",
        "\t\t\t\tset_global_flag = fork_save_start_buildings_applied",
        "\t\t\t\t%s = { fork_save_start_apply_buildings = yes }" % tag,
        "\t\t\t}",
        "\t\t}",
        "\t}",
        "}",
        ""]

    write(EFFECTS, "\n".join(eff))
    write(ON_ACTIONS, "\n".join(ona))
    print("Wrote %s" % os.path.relpath(EFFECTS, ROOT))
    print("Wrote %s" % os.path.relpath(ON_ACTIONS, ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
