# Worklog

One entry per session, newest first.

## 2026-11-28 — Socialist name form, Bhutan, noreply email

- The user tested the branch in game and reported no problems.
- Rewrote the branch's first four commits to use the GitHub noreply address as author and committer, before the first push; this repository's `user.email` is now that address.
- Decision record `fork/decisions/0002-socialist-name-form.md`: scheme socialist names become "Socialist Republic of X" (186 keys including `_DEF`); the mod's own socialist names stay. Rule 4 in `fork/conventions/naming.md` updated.
- Bhutan: "Kingdom of Bhutan", socialist keys, and "Druk Empire" as the base of `BHU_DRUK` (0001 judgement call 17); removed from the backlog.
- Corrected the `.mod` facts in `AGENTS.md`.
- Commits: `7cb283f9` (socialist form), `ca5c3b12` (Bhutan), and the commit that adds this entry.

## 2026-11-28 — Full official country names

- Created branch `country-full-names` from tag `1.7.2`.
- Set up the fork documentation: `AGENTS.md`, `CLAUDE.md`, `fork/conventions/naming.md`, `fork/backlog.md`, this worklog.
- Added `localisation/replace/zz_fork_country_names_l_english.yml`: 2,600 keys, of which 1,097 override upstream keys and 1,503 are new (922 of the new keys reproduce the current cosmetic fallback).
- Added `fork/data/country_names.tsv` (every key with old value, new value, basis, confidence, new-key flag) and `fork/tools/audit_country_names.py`.
- Decision record: `fork/decisions/0001-country-full-names.md`.
- Verification: the audit reports no problems in the override file (BOM, header, duplicates, quotes, `$REF$`s, upstream-or-new keys). In-game tests are still pending.
- Commits: `b57e2c5c` (docs scaffold), `728ca42e` (override file), `37e4e16d` (audit tool), and the commit that adds the data, decision record, backlog and this entry.
