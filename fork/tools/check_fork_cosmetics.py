#!/usr/bin/env python3
"""Static checks for the fork's name cosmetics (decision 0005).

Checks, for the fork script files (common/*/zz_fork_*.txt):
- braces balance and the files are plain ASCII;
- every on_action name is listed in common/on_actions/_documentation.md (on_<x>_TAG with a real tag);
- every character id, focus id, tag and scripted trigger/effect they use exists in the repository;
- every cosmetic they set has name keys (base, _DEF, _ADJ, every ideology and its _DEF) whose
  $REF$s resolve, is not also set by Kaiserreich, and has every flag variant of its tag in all
  three sizes (gfx/flags, gfx/flags/medium, gfx/flags/small);
- the trigger fork_has_kr_cosmetic_tag lists exactly the cosmetic tags Kaiserreich sets.

Usage (from the repository root):
    python3 -I fork/tools/check_fork_cosmetics.py                       # run the checks
    python3 -I fork/tools/check_fork_cosmetics.py --kr-cosmetic-trigger # print the trigger body
Re-run after every upstream update. Exit status 1 when a check fails.
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_country_names as audit  # noqa: E402

IDEOLOGIES = audit.IDEOLOGIES
FLAG_DIRS = ["gfx/flags", "gfx/flags/medium", "gfx/flags/small"]
KR_TRIGGER = "fork_has_kr_cosmetic_tag"
# Effects, triggers and block fields built into the engine that the fork files write as `name = yes/no`.
BUILTIN = {"drop_cosmetic_tag",
           # decision 0006 and later
           "abort_when_not_enabled", "dismantle_faction", "has_capitulated", "is_faction_leader",
           "is_in_faction", "leave_faction", "popup", "show_modifiers", "allow_achievements",
           # decision 0014
           "include_constructions", "instant_build", "is_ai",
           # decision 0015
           "active", "exists", "promote_leader",
           # decision 0016
           "fire_only_once",
           # decision 0020
           "always", "has_war",
           # decision 0021
           "elections_allowed",
           # decision 0023: diplomatic rules, capital and front control fields
           "can_create_factions", "can_join_factions", "can_not_declare_war",
           "remember_old_capital", "execute_order", "manual_attack",
           # decision 0026: state trigger for naval invasion eligibility
           "is_coastal",
           # decision 0030: keep domestic focuses when undoing a rival government
           "uncomplete_children"}
# Scope keywords that may stand where a tag is expected (`tag = FROM`).
SCOPE_KEYWORDS = {"ROOT", "FROM", "PREV", "THIS", "OWNER", "CONTROLLER"}
COMMENT = re.compile(r"#.*")


def read(path):
    with open(path, encoding="utf-8-sig", errors="replace") as fh:
        return fh.read()


def strip_comments(text):
    return "\n".join(COMMENT.sub("", line) for line in text.split("\n"))


def walk_txt(sub, fork=None):
    """Yield paths of .txt files under sub; fork=True only zz_fork_, False only upstream."""
    for dp, _, files in os.walk(os.path.join(ROOT, sub)):
        for f in sorted(files):
            if not f.endswith(".txt"):
                continue
            is_fork = f.startswith("zz_fork_")
            if fork is None or fork == is_fork:
                yield os.path.join(dp, f)


def top_level_names(text, depth_wanted=0):
    """Names opened with `name = {` at the given brace depth."""
    names, depth = set(), 0
    for m in re.finditer(r"([A-Za-z0-9_.\-]+)\s*=\s*\{|\{|\}", strip_comments(text)):
        tok = m.group(0)
        if tok == "}":
            depth -= 1
        elif tok == "{":
            depth += 1
        else:
            if depth == depth_wanted:
                names.add(m.group(1))
            depth += 1
    return names


def kr_cosmetics():
    pat = re.compile(r"set_cosmetic_tag\s*=\s*([A-Za-z0-9_]+)")
    found = set()
    for sub in ("common", "events", "history"):
        for p in walk_txt(sub, fork=False):
            found.update(pat.findall(strip_comments(read(p))))
    return found


def main():
    if "--kr-cosmetic-trigger" in sys.argv:
        print("\tOR = {")
        for c in sorted(kr_cosmetics()):
            print("\t\thas_cosmetic_tag = %s" % c)
        print("\t}")
        return 0

    problems = []
    fork_files = [p for sub in ("common",) for p in walk_txt(sub, fork=True)]
    texts = {}
    for p in fork_files:
        rel = os.path.relpath(p, ROOT)
        raw = open(p, "rb").read()
        try:
            raw.decode("ascii")
        except UnicodeDecodeError:
            problems.append("%s: not plain ASCII" % rel)
        text = strip_comments(raw.decode("utf-8", errors="replace"))
        texts[rel] = text
        depth = 0
        for n, line in enumerate(text.split("\n"), 1):
            depth += line.count("{") - line.count("}")
            if depth < 0:
                problems.append("%s:%d: closing brace without an opening one" % (rel, n))
                depth = 0
        if depth != 0:
            problems.append("%s: braces do not balance (depth %d at end)" % (rel, depth))
    print("Fork script files: %d" % len(fork_files))
    for rel in sorted(texts):
        print("  " + rel)

    tags, _ = audit.tags_and_cosmetics()
    tags = set(tags)

    # on_actions
    doc = read(os.path.join(ROOT, "common", "on_actions", "_documentation.md"))
    documented = set(re.findall(r"`(on_[a-z_A-Z]+)`", doc))
    n_on = 0
    for rel, text in texts.items():
        if "/on_actions/" not in "/" + rel.replace(os.sep, "/"):
            continue
        for name in top_level_names(text, depth_wanted=1):
            n_on += 1
            m = re.match(r"^(on_[a-z]+)_([A-Z][A-Z0-9]{2})$", name)
            if name in documented:
                continue
            if m and (m.group(1) + "_TAG") in documented and m.group(2) in tags:
                continue
            problems.append("%s: on_action %s is not in _documentation.md" % (rel, name))
    print("On_action blocks checked: %d" % n_on)

    # references
    characters = set()
    for p in walk_txt(os.path.join("common", "characters")):
        characters |= top_level_names(read(p), depth_wanted=1)
    foci = set()
    for p in walk_txt(os.path.join("common", "national_focus")):
        foci.update(re.findall(r"\bid\s*=\s*([A-Za-z0-9_]+)", strip_comments(read(p))))
    scripted = set()
    for sub in ("scripted_triggers", "scripted_effects"):
        for p in walk_txt(os.path.join("common", sub)):
            scripted |= top_level_names(read(p))
    all_text = "\n".join(texts.values())
    refs = [("character", set(re.findall(r"(?<![A-Za-z0-9_])(?:has_character|character)\s*=\s*([A-Za-z0-9_]+)", all_text)),
             characters),
            ("focus", set(re.findall(r"has_completed_focus\s*=\s*([A-Za-z0-9_]+)", all_text)), foci),
            ("tag", set(re.findall(r"(?:original_tag|\btag)\s*=\s*([A-Za-z0-9_]+)", all_text)),
             tags | SCOPE_KEYWORDS),
            ("scripted trigger/effect",
             set(re.findall(r"([A-Za-z0-9_]+)\s*=\s*(?:yes|no)\b", all_text)), scripted | BUILTIN)]
    for kind, used, defined in refs:
        missing = sorted(used - defined)
        print("%s ids used: %d, missing: %d" % (kind.capitalize(), len(used), len(missing)))
        for x in missing:
            problems.append("%s %s is not defined in the repository" % (kind, x))

    # cosmetics set by the fork
    loc, _ = audit.load()
    kr_cos = kr_cosmetics()
    fork_cos = sorted(set(re.findall(r"set_cosmetic_tag\s*=\s*([A-Za-z0-9_]+)", all_text)))
    print("Fork cosmetics: %d (%s)" % (len(fork_cos), ", ".join(fork_cos)))
    for c in fork_cos:
        if c in kr_cos:
            problems.append("%s is also set by Kaiserreich" % c)
        if not re.match(r"^[A-Z][A-Z0-9]{2}_fork_", c):
            problems.append("%s does not follow the <TAG>_fork_<x> pattern" % c)
            continue
        tag = c[:3]
        keys = [c, c + "_DEF", c + "_ADJ"] + ["%s_%s%s" % (c, i, s) for i in IDEOLOGIES for s in ("", "_DEF")]
        for k in keys:
            if k not in loc:
                problems.append("%s: name key %s missing" % (c, k))
                continue
            value = audit.resolve(loc, loc[k][0])
            if audit.REF.search(value):
                problems.append("%s: %s does not resolve (%s)" % (c, k, value))
        variants = set()
        for d in FLAG_DIRS:
            for f in os.listdir(os.path.join(ROOT, d)):
                m = re.match(r"^%s(_(%s))?\.tga$" % (tag, "|".join(IDEOLOGIES)), f)
                if m:
                    variants.add(m.group(1) or "")
        variants.add("")
        for v in sorted(variants):
            for d in FLAG_DIRS:
                if not os.path.exists(os.path.join(ROOT, d, c + v + ".tga")):
                    problems.append("%s: flag %s/%s%s.tga missing" % (c, d, c, v))
        print("  %s: %d name keys, %d flag variants x 3 sizes" % (c, len(keys), len(variants)))

    # the Kaiserreich-cosmetic trigger
    trig = None
    for rel, text in texts.items():
        m = re.search(r"^%s\s*=\s*\{(.*?)^\}" % KR_TRIGGER, text, re.S | re.M)
        if m:
            trig = set(re.findall(r"has_cosmetic_tag\s*=\s*([A-Za-z0-9_]+)", m.group(1)))
    if trig is None:
        problems.append("trigger %s not found" % KR_TRIGGER)
    else:
        print("%s: %d cosmetic tags; Kaiserreich sets %d" % (KR_TRIGGER, len(trig), len(kr_cos)))
        for c in sorted(kr_cos - trig):
            problems.append("%s misses Kaiserreich cosmetic %s (re-run with --kr-cosmetic-trigger)" % (KR_TRIGGER, c))
        for c in sorted(trig - kr_cos):
            problems.append("%s lists %s, which Kaiserreich no longer sets" % (KR_TRIGGER, c))
        for c in sorted(trig & set(fork_cos)):
            problems.append("%s lists the fork's own cosmetic %s" % (KR_TRIGGER, c))

    print("Problems: %d" % len(problems))
    for p in problems:
        print("  " + p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
