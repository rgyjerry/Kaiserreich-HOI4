#!/usr/bin/env python3
"""Audit country names in the Kaiserreich fork.

Lists every country-name key (base, ideology, cosmetic) with its effective English value
after the fork's override files, and flags map names that still lack a government-form word.
Also checks the fork override file (BOM, header, duplicates, quotes, $REF$ resolution, and
that every key either exists upstream or is marked as new in fork/data/country_names.tsv).

Usage (from the repository root):
    python3 -I fork/tools/audit_country_names.py            # summary
    python3 -I fork/tools/audit_country_names.py --list     # every name key, tab-separated
    python3 -I fork/tools/audit_country_names.py --short    # only the flagged short names
Re-run after every upstream update.
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FORK_PREFIX = "zz_fork_"
OVERRIDE = os.path.join(ROOT, "localisation", "replace", "zz_fork_country_names_l_english.yml")
TSV = os.path.join(ROOT, "fork", "data", "country_names.tsv")
IDEOLOGIES = ["totalist", "syndicalist", "radical_socialist", "social_democrat", "social_liberal",
              "market_liberal", "social_conservative", "authoritarian_democrat", "paternal_autocrat",
              "national_populist"]
# A map name counts as "full" when it contains one of these words.
FORM_WORDS = re.compile(
    r"\b(Republic|Kingdom|Kingdoms|Empire|State|States|Federation|Confederation|Confederacy|Union|"
    r"Commonwealth|Dominion|Sultanate|Emirate|Khanate|Tsardom|Duchy|Principality|Imamate|Caliphate|"
    r"Protectorate|Protectorates|Colony|Territory|Territories|Realm|Mandate|Government|Council|Commune|Communes|Administration|"
    r"Settlement|League|Raj|Directorate|Regency|Junta|Syndicates|Phodrang|Free City|"
    r"Kampuchea|Jamahiriya|Mutasarrifate|Beylik|Hetmanate|Assembly|Congress|Authority|Legation|"
    r"Concession|Provinces|Province|Prefecture|Khedivate|Generalgouvernement|Zone|Circle)\b")
# Deliberate names without a form word (historical colonial names); reported separately.
ACCEPTED = {"German South West Africa", "German East Africa", "Portuguese Angola",
            "Portuguese Mozambique", "Portuguese Guinea", "Northern Rhodesia", "Southern Rhodesia",
            "British West Africa", "Democratic Kampuchea"}
LINE = re.compile(r'^\s*([A-Za-z0-9_.\-]+):\d*\s*"(.*)"\s*(#.*)?$')
REF = re.compile(r"\$([A-Za-z0-9_.\-]+)\$")
BASE_GAME = os.path.expanduser("~/Library/Application Support/Steam/steamapps/common/Hearts of Iron IV")


def read_loc(path):
    rows = []
    with open(path, encoding="utf-8-sig", errors="replace") as fh:
        for n, line in enumerate(fh, 1):
            m = LINE.match(line)
            if m:
                rows.append((m.group(1), m.group(2), n))
    return rows


def load(include_fork=True):
    """Return {key: (value, relpath, line)}; replace/ beats english/, the fork file beats both."""
    layers = {"vanilla": {}, "english": {}, "replace": {}, "fork": {}}
    mod_names = set()
    for sub in ("english", "replace"):
        base = os.path.join(ROOT, "localisation", sub)
        for dirpath, _, files in os.walk(base):
            for f in sorted(files):
                if not f.endswith("l_english.yml"):
                    continue
                mod_names.add(f)
                layer = "fork" if f.startswith(FORK_PREFIX) else sub
                if layer == "fork" and not include_fork:
                    continue
                p = os.path.join(dirpath, f)
                for k, v, n in read_loc(p):
                    layers[layer].setdefault(k, (v, os.path.relpath(p, ROOT), n))
    vbase = os.path.join(BASE_GAME, "localisation", "english")
    if os.path.isdir(vbase):
        for dirpath, _, files in os.walk(vbase):
            for f in sorted(files):
                if f.endswith("l_english.yml") and f not in mod_names:
                    for k, v, n in read_loc(os.path.join(dirpath, f)):
                        layers["vanilla"].setdefault(k, (v, "base game: " + f, n))
    merged = {}
    for layer in ("vanilla", "english", "replace", "fork"):
        merged.update(layers[layer])
    return merged, layers


def resolve(loc, value, depth=0):
    if depth > 10:
        return value
    return REF.sub(lambda m: resolve(loc, loc[m.group(1)][0], depth + 1) if m.group(1) in loc else m.group(0), value)


def tags_and_cosmetics():
    tags = set()
    tdir = os.path.join(ROOT, "common", "country_tags")
    for f in os.listdir(tdir):
        with open(os.path.join(tdir, f), encoding="utf-8-sig", errors="replace") as fh:
            for line in fh:
                m = re.match(r"\s*([A-Z][A-Z0-9]{2})\s*=", line)
                if m:
                    tags.add(m.group(1))
    cos = set()
    pat = re.compile(r"set_cosmetic_tag\s*=\s*([A-Za-z0-9_]+)")
    for sub in ("common", "events", "history"):
        for dirpath, _, files in os.walk(os.path.join(ROOT, sub)):
            for f in files:
                if f.endswith(".txt"):
                    with open(os.path.join(dirpath, f), encoding="utf-8-sig", errors="replace") as fh:
                        cos.update(pat.findall(fh.read()))
    return sorted(tags), sorted(cos - tags)


def name_keys(loc, prefix):
    keys = [prefix] + [prefix + "_" + i for i in IDEOLOGIES]
    return [k for k in keys if k in loc]


def check_override(loc_all, layers):
    problems = []
    raw = open(OVERRIDE, "rb").read()
    if not raw.startswith(b"\xef\xbb\xbf"):
        problems.append("override file has no UTF-8 BOM")
    lines = raw.decode("utf-8-sig").split("\n")
    if lines[0].strip() != "l_english:":
        problems.append("first line is not 'l_english:'")
    seen = {}
    for n, line in enumerate(lines[1:], 2):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        m = LINE.match(line)
        if not m or line.count('"') != 2:
            problems.append("line %d: malformed or unbalanced quotes: %s" % (n, s))
            continue
        k, v = m.group(1), m.group(2)
        if k in seen:
            problems.append("line %d: duplicate key %s (first at line %d)" % (n, k, seen[k]))
        seen[k] = n
        for r in REF.findall(v):
            if r not in loc_all:
                problems.append("line %d: %s refers to undefined $%s$" % (n, k, r))
    upstream = set(layers["english"]) | set(layers["replace"])
    new_keys = set()
    if os.path.exists(TSV):
        with open(TSV, encoding="utf-8") as fh:
            next(fh)
            for row in fh:
                c = row.rstrip("\n").split("\t")
                if len(c) >= 6 and c[5] == "yes":
                    new_keys.add(c[0])
    for k in seen:
        if k not in upstream and k not in new_keys:
            problems.append("%s is neither an upstream key nor marked new in country_names.tsv" % k)
    for k in new_keys:
        if k in upstream:
            problems.append("%s is marked new in country_names.tsv but exists upstream" % k)
    return len(seen), len([k for k in seen if k in new_keys]), problems


def main():
    loc, layers = load()
    tags, cosmetics = tags_and_cosmetics()
    rows = []
    for kind, prefixes in (("tag", tags), ("cosmetic", cosmetics)):
        for p in prefixes:
            keys = name_keys(loc, p)
            if not keys:
                rows.append((kind, p, "(no keys)", "", ""))
                continue
            shadowed = all((p + "_" + i) in loc for i in IDEOLOGIES)
            for k in keys:
                v = resolve(loc, loc[k][0])
                if FORM_WORDS.search(v) or REF.search(v):
                    flag = ""
                elif v in ACCEPTED:
                    flag = "accepted"
                elif k == p and shadowed:
                    flag = "short-unused"  # every ideology has its own key, so the base never shows
                else:
                    flag = "SHORT"
                rows.append((kind, p, k, v, flag))
    if "--list" in sys.argv or "--short" in sys.argv:
        print("kind\tprefix\tkey\teffective_value\tflag")
        for r in rows:
            if "--short" in sys.argv and r[4] != "SHORT":
                continue
            print("\t".join(r))
        return
    n_keys, n_new, problems = check_override(loc, layers)
    short = [r for r in rows if r[4] == "SHORT"]
    print("Override file: %d keys, %d new keys" % (n_keys, n_new))
    print("Override problems: %d" % len(problems))
    for p in problems:
        print("  " + p)
    print("Tags: %d, cosmetic tags: %d, name keys listed: %d" % (
        len(tags), len(cosmetics), len([r for r in rows if r[2] != "(no keys)"])))
    print("Prefixes with no name keys: %d" % len([r for r in rows if r[2] == "(no keys)"]))
    print("Short names (no government-form word): %d keys in %d prefixes" % (
        len(short), len({r[1] for r in short})))
    print("Accepted colonial names without a form word: %d" % len([r for r in rows if r[4] == "accepted"]))
    print("Short base names never shown (every ideology has its own key): %d" % len(
        [r for r in rows if r[4] == "short-unused"]))
    print("Run with --short to list the SHORT ones.")


if __name__ == "__main__":
    main()
