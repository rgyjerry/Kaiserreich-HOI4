# Kaiserreich personal fork

A personal fork of the Kaiserreich mod for Hearts of Iron IV, used as a long-term project for small, well-documented changes on top of an upstream release. Every file here may be published, so the repository holds no personal information: no names, emails, save files or campaign details.

## Where things are

- Upstream mod files: everything outside `fork/` and the files named `zz_fork_*`.
- Fork documentation: `fork/`.
  - `fork/conventions/`: living rules, e.g. `naming.md` for country names.
  - `fork/decisions/NNNN-<topic>.md`: one decision record per topic.
  - `fork/data/`: tables behind a decision (e.g. `country_names.tsv`).
  - `fork/backlog.md`: open work, script-level cases, in-game tests, unresolved questions.
  - `fork/worklog.md`: one entry per session.
  - `fork/tools/`: re-runnable scripts. Run them with `python3 -I`.
- Fork overrides: `localisation/replace/zz_fork_*_l_english.yml`.
- Fork scripts (new files only): `common/scripted_triggers/zz_fork_*.txt`, `common/scripted_effects/zz_fork_*.txt`, `common/decisions/zz_fork_*.txt`, `common/on_actions/zz_fork_*.txt`, `common/ai_strategy/zz_fork_*.txt`, `common/game_rules/zz_fork_*.txt`, `common/ideas/zz_fork_*.txt`, `events/zz_fork_*.txt`, plus fork cosmetic flags `gfx/flags/**/<TAG>_fork_*.tga`. Fork country tags (decision 0015: `SPB`): `common/country_tags/01_fork_countries.txt` (it must sort before `zz_dynamic_countries.txt`), `common/countries/zz_fork_*.txt`, `history/countries/<TAG> - <name>.txt` and `gfx/flags/**/<TAG>.tga`. Script files are plain ASCII with CRLF line ends, like KR's.
- Generated local files (`zz_fork_*_generated_*.txt`, listed in `.gitignore`) are written by a `fork/tools/` script from the user's own saves and are never committed. As of decision 0008 these are the two save-start effect files.
- Upstream script edits, only where no override mechanism exists (a single KR event cannot be overridden from another file): every added line ends with `# fork NNNN`, the number of its decision record, so `git grep "# fork "` lists them. Edited upstream files: `events/ENT events (Entente).txt` (0006); `common/ideas/GER ideas (Germany).txt` (0007); `events/GER events (Germany Domestic).txt` and `common/scripted_effects/GER effects (Germany).txt` (0007, 0016); `events/RUS events (Russia).txt` (0010, 0017, 0021); `events/04 Levant Crisis Post-War events.txt` (0011); `common/decisions/GER decisions (Germany).txt` (0012, 0016); `common/decisions/GBR decisions (United Kingdom).txt` (0013); `common/scripted_effects/RUS effects (Russia).txt` (0015, 0021, 0030), `common/national_focus/RUS focus (Russia).txt` and `events/RSA events (Free Russian Army).txt` (0015); `common/national_focus/FER focus (Far Eastern Army).txt`, `events/FER events (Far Eastern Army).txt` and `events/FIN events (Finland).txt` (0030); `history/states/93 - Brest.txt`, `history/states/997 - Polesia.txt`, `common/decisions/UKR decisions (Ukraine).txt` and `events/UKR events (Ukraine).txt` (0019).

## Repository facts

- Remotes: `origin` is the public fork (`rgyjerry/Kaiserreich-HOI4`), `upstream` is `Kaiserreich/Kaiserreich-HOI4`. The clone started shallow at tag `1.7.2`.
- The launcher reads `../Kaiserreich-HOI4.mod`, outside this repository. It keeps `name = "Kaiserreich"` so existing saves still match. The launcher rewrites this file: on 2026-11-28 it set an absolute `path` and added back `remote_file_id = "1521695605"` (the value in `descriptor.mod`), yet still lists the mod as local.
- The base game lives at `~/Library/Application Support/Steam/steamapps/common/Hearts of Iron IV/`. A file in this mod with the same path wins; otherwise the base-game file applies.
- As of 1.7.2, Kaiserreich overrides plane airframes (`plane_airframes.txt`), ship hulls, MIO organisations, technologies, doctrines and localisation. It leaves plane and ship modules (`00_plane_modules.txt`, `00_ship_modules.txt`) and most defines (`00_defines.lua`) to the base game, adding only `KR_defines.lua`. Kaiserreich-specific rules: medium airframes cannot take the Close Air Support role, and the modern hulls have their own slot layouts. Re-check after an upstream update.

## Override-file policy

Leave upstream files untouched whenever an override can do the job, so upstream updates merge cleanly. For localisation, put fork keys in `localisation/replace/zz_fork_<topic>_l_english.yml`: UTF-8 with BOM, first line `l_english:`, lines ` KEY: "value"`, grouped by region with comments. Edit an upstream file only when no override mechanism exists, and record why in the decision record.

## Country names

Rules live in `fork/conventions/naming.md`; the current list of overrides is `fork/data/country_names.tsv`. After any upstream update, re-run `python3 -I fork/tools/audit_country_names.py` and `python3 -I fork/tools/check_fork_cosmetics.py` (the second fails when KR's list of cosmetic tags changes; `--kr-cosmetic-trigger` prints the new list), and check their output against `fork/backlog.md`.

## Workflow

1. Branch per change from the current base (`git switch -c <topic>`).
2. Read `fork/backlog.md` and the relevant decision records before proposing anything.
3. Verify every key or value against the current files; research notes and reports are leads, not facts. Leave a visible gap where a fact is unknown.
4. Write a decision record for each new topic, and update the convention it touches.
5. Commit in logical steps, staging files by name. Commit messages carry no AI attribution. Push only when asked.
6. Add a `fork/worklog.md` entry: date, what was done, decision records, commit hashes.
7. Delete temporary files and one-off scripts; keep only `fork/tools/`.
