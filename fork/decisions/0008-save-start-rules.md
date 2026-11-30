# 0008 — Game rules: start Germany with a save's progress

**Status:** accepted and implemented on branch `save-start-rules` (2026-11-30). The user's in-game test the same day found the buildings rule doing nothing; that bug is fixed (see "Fix" below). The fix is not yet tested in game.

## Context

The user wanted two game-setting options: one to start with the technology and Special Projects of their current save, and one to start with its infrastructure, air bases, anti-air and radar. The save read on 2026-11-30 is German, dated 1940-01-14. It has 289 technologies (235 beyond the 1936 start), none in progress, and 21 completed Special Projects. Germany owns 43 states, all German at the 1936 start.

## Decision

The user accepted these recommendations:

1. **A re-runnable tool**, `fork/tools/build_save_start_rules.py`, reads the latest save and writes the effects. Re-run it after playing on.
2. **Germany only**: when a rule is on, `GER` gets the content at the start, whether or not a player controls it.
3. **Special Projects**: only the completed projects. Breakthrough values are not included, because their unit is unclear, and neither are research facilities, which were not asked for.
4. **Buildings**: only the states Germany owns, raised and never lowered. Puppets' buildings are not included.
5. **Doctrines are not included.**

## Mechanism

- `common/game_rules/zz_fork_save_start_rules.txt`: rules `fork_save_start_tech` and `fork_save_start_buildings`, options `DEFAULT` (off) and `FORK_SAVE_START_ON`, in KR's group "Country Paths - Central / Northern Europe" next to the Black Monday card game rule. The "on" options disable achievements.
- The tool writes `common/scripted_effects/zz_fork_save_start_generated_effects.txt` and `common/on_actions/zz_fork_save_start_generated_on_actions.txt`:
  - `on_startup`, which runs once in global scope (base `00_on_actions.txt`), applies each rule once, guarded by a global flag;
  - `fork_save_start_apply_tech` uses `set_technology` (with `popup = no`) for every technology;
  - under `has_dlc = "Gotterdammerung"` (KR's spelling), it uses `complete_special_project` with `show_modifiers = no` for each project not yet completed, as KR does in `HOL focus (Netherlands).txt`;
  - `fork_save_start_apply_buildings` uses `set_building_level` per state where the state is owned by `GER` and `<building> < level` (the building-level trigger KR uses in `common/ai_strategy/JAP.txt`).
- **The two generated files are in `.gitignore`.** `AGENTS.md` says the repository holds no campaign details, and these describe one campaign. Without them the rules do nothing, and each rule's description says so. The rules, the tool and the text are committed.
- Text: `localisation/replace/zz_fork_save_start_l_english.yml`.
- `fork/tools/check_fork_cosmetics.py` scans every `zz_fork_*` script under `common/`. Its list of engine keywords now includes those used since decision 0006, and it accepts scope keywords (`FROM`, `ROOT`, …) where a tag is expected. Before this it reported eight false problems for the 0006 files.

## Checks done

- Every technology and Special Project in the generated file exists in KR or the base game.
- Braces balance, and the files are ASCII with CRLF line ends.
- The fork checker reports 0 problems.

## Untested assumptions

- `set_building_level` builds the levels at once, as in KR's radar and nuclear special projects, and it accepts `infrastructure`, `air_base`, `anti_air_building` and `radar_station`.
- The `<building> < N` trigger works for all four buildings, not only `air_base`.
- Giving 1938–1940 technology and projects on 1 January 1936 does not break KR start-up scripts that check German technology.

## Fix, 2026-11-30

In the user's test, every German building stayed at its 1936 value; for example, East Prussia kept infrastructure 3, air base 6 and anti-air 2. `logs/error.log` showed the cause:

    common/on_actions/zz_fork_save_start_generated_on_actions.txt:24: fork_save_start_apply_buildings: Invalid Scope, ... provided: None

`on_startup` runs in no scope, and the engine rejects a scripted effect called there. The technology effect was already called inside `GER = { }`, so it ran. The tool now calls the buildings effect the same way, inside `GER = { }`. It also requires `country_exists = GER`, as the technology rule does. The states inside the effect are addressed by id, so the effect itself is unchanged.

A game already started with the faulty file keeps its 1936 buildings, because the rule runs once, on the first day.
