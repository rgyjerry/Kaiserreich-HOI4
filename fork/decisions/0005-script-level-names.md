# 0005 — Script-level country names (group C)

**Status:** accepted and implemented on branch `country-names-scripts` (2026-11-28). Not tested in game. Adds rule 10 to `fork/conventions/naming.md`; it applies where rule 8 had left a shared key.

## Context

Some name keys serve two situations, mostly a monarchy and the republic that can follow it. Rule 8 left them, or named them for the likelier situation, because a real fix needs a script change. Three read-only research passes traced every case in the KR 1.7.2 scripts. The user approved a plan for each case: eleven fork cosmetic tags, a set of localisation-only fixes, and a list of cases to leave alone.

## Mechanism

New fork files only. No upstream file is edited.

- `common/scripted_triggers/zz_fork_country_names_triggers.txt`:
  - `fork_has_kr_cosmetic_tag` is true when the country has any cosmetic tag that KR sets.
  - `fork_<COSMETIC>_state` is one trigger per case, giving the situation the fork cosmetic stands for.
- `common/scripted_effects/zz_fork_country_names_effects.txt`:
  - `fork_update_name_cosmetic` dispatches by `original_tag`, so dynamic civil-war copies are covered.
  - `fork_update_name_cosmetic_<TAG>` is the effect for each tag.
- `common/on_actions/zz_fork_country_names_on_actions.txt`: the dispatcher runs from `on_ruling_party_change` and from `on_weekly_<TAG>` for each of the eleven tags. Weekly is needed because abdications, releases and the annexation "liberate as republic" options change the state without a party change. KR's `puppet_released_tag` drops cosmetics on release (`common/scripted_effects/01_Annexation effects.txt:349-352`). On_actions blocks with the same name merge across files; KR already defines `on_weekly_BEL` (`common/on_actions/on_actions_Netherlands_and_Belgium.txt:323`).
- Flags: every flag variant of the tag (`<TAG>.tga` and `<TAG>_<ideology>.tga`) is copied to `<TAG>_fork_<x>[_<ideology>].tga` in `gfx/flags/`, `gfx/flags/medium/` and `gfx/flags/small/`, so the flag looks unchanged. That makes 123 files.
- Colours: no entry in `common/countries/cosmetic.txt`. Most KR cosmetics have none (`POR_monarchy` has one, while `SWENOR`, `ALB_kingdom`, `BEL_flanders_wallonia` and `PER_monarchy` do not), so the owner tag's colour is assumed to apply.
- Names: in `localisation/replace/zz_fork_country_names_l_english.yml`. Every key is in `fork/data/country_names.tsv` with the basis "decision 0005".

## Safety rules

1. The fork cosmetic is set only when the country has no cosmetic at all. The game has no "has any cosmetic" trigger, so `fork_has_kr_cosmetic_tag` lists every cosmetic KR sets: all 441 literal `set_cosmetic_tag` values outside the fork files, comments excluded. The only templated one is the Chinese `[CURRENT_TAG]_KMT` (`common/scripted_effects/01_China effects.txt:1438`), which none of the eleven tags can receive. This is stricter than the approved per-tag lists: it also covers generic cosmetics applied to other tags, such as `BEL` on Belgian tags or `SWENOR`. `check_fork_cosmetics.py` fails when the list no longer matches the KR files.
2. A KR cosmetic is never dropped or replaced. An effect drops a cosmetic only after testing `has_cosmetic_tag = <TAG>_fork_<x>`.
3. The fork cosmetic is dropped, or not set, when the government is socialist. KR's global socialist drop (`common/on_actions/00_on_actions_global.txt:1278-1320`) matches only `<TAG>_monarchy`, `_kingdom` and `_entente`. Socialist governments then use the tag's own socialist names. Each fork cosmetic still has socialist keys equal to the tag's, as a fallback.
4. If KR later sets its own cosmetic, `set_cosmetic_tag` replaces the fork's. Rule 1 stops the fork from setting its cosmetic back while KR's is present.
5. Royal characters are used rather than KR's `is_monarchy` where noted. `is_monarchy` (`common/scripted_triggers/_government_scripted_triggers.txt:465`) checks only that the current leader has `monarch > 0`, so it fails while a prime minister leads.

## Cases

| Tag | Fork cosmetic | Set when (and no cosmetic, not socialist) | Evidence | Names (basis) |
|---|---|---|---|---|
| SWE | `SWE_fork_republic` | none of `SWE_gustaf_bernadotte`, `SWE_gustaf_adolf_bernadotte`, `SWE_gustaf_adolf_bernadotte_jr` present | all three are recruited at start (`history/countries/SWE - Sweden.txt:161-163`); only `SWE_remove_monarchy` retires them (`SWE effects (Sweden).txt:229`), called by focus, event and annexation 1056 (`00 Annexation events 1 - Europe.txt:12346`; option `.b` at 12418) | Republic of Sweden / Swedish State (rule 4) |
| DEN | `DEN_fork_republic` | none of `DEN_christian_af_glucksborg`, `DEN_frederik_af_glucksborg`, `DEN_aage_af_glucksborg` present | `DEN_remove_monarchy` (`DEN effects (Denmark).txt:307`); annexation 1052.b (`…Europe.txt:11618`); Christian's death keeps Frederik (`DEN events (Denmark).txt:2192`) | Republic of Denmark / Danish State (rule 4; KR's own `DEN_national_populist` is also "Danish State") |
| NOR | `NOR_fork_republic` | `NOR_haakon_vii` not present | `NOR_remove_monarchy` (`NOR effects (Norway).txt:148`); 1055.b (`…Europe.txt:12233`) | Republic of Norway / Norwegian State (rule 4) |
| HOL | `HOL_fork_republic` | neither `HOL_wilhelmina_van_orange_nassau` nor `HOL_juliana_van_orange_nassau` present | `HOL_remove_monarchy` (`HOL effects (Netherlands).txt:89`); 1048.a (`…Europe.txt:10715`); abdication keeps Juliana (`HOL events (Netherlands).txt:720-726`) | Dutch Republic (KR, `netherlands_starting_events.9.d`) / Dutch State (rule 4). Base `HOL` becomes "Kingdom of the Netherlands" (KR text, e.g. `MAF_jan_cornelius_van_sambeek_advisor_desc`). HOL has only socialist ideology keys, so the base is the kingdom's name for every other ideology |
| BEL | `BEL_fork_republic` | none of `BEL_albert_van_belgie`, `BEL_leopold_van_belgie`, `BEL_karel_van_vlaanderen` present | `BEL_remove_monarchy` (`BEL effects (Belgium).txt:325`). BEL starts with KR's `BEL_flanders_wallonia` (`history/countries/BEL - Belgium.txt:7`), so the fork cosmetic applies only after KR drops it | Belgian Republic for every non-socialist ideology (KR, `belgium_events.44.t`). Base `BEL` becomes "Kingdom of Belgium" (KR, `flanders_wallonia_events.43.t`). The interim before the referendum shows "Belgian Republic" (accepted) |
| PRE | `PRE_fork_republic` | `is_monarchy = no` | annexation 1006.a promotes Eitel Friedrich for every non-socialist ideology; 1006.b releases a republic (`…Europe.txt:1682-1790`); Eitel is a monarch (`history/countries/PRE - Prussia.txt:29`) | Prussian Republic (KR, `annexation_events.1006.b`); base stays "Kingdom of Prussia"; flags copied from `PRE.tga` and its variants |
| WAL | `WAL_fork_republic` | `is_monarchy = no` | Adalbert abdicates (`WAL events (Wallonia).txt:358-380`); Adalbert is a monarch (`BEL - Belgium.txt:221`); WAL release paths (`BEL effects (Belgium).txt:60-112`) | Walloon Republic for every non-socialist ideology (KR, `WAL_Reform_Into_A_Republic_desc`); base stays "Wallonia" |
| IRQ | `IRQ_fork_kingdom` | `is_monarchy = yes` | al-Sa'adun made monarch (`IRQ events (Iraq).txt:276`, `:385`); coup event 13 (`:620`) | Kingdom of Iraq (rule 4, traditional ruler; no KR text). Base `IRQ` becomes "Iraqi Republic" (KR, `iraq_events.2.t`); IRQ has no non-socialist ideology keys; KR's socialist names stay |
| SKM | `SKM_fork_kingdom` | `is_monarchy = yes` | Namgyal is a monarch (`history/countries/SKM - Sikkim.txt:37-40`); release option 3038.b (`00 Annexation events 3 - Asia & Oceania.txt:8060`) | Kingdom of Sikkim (KR, `nepal_events.30.d`). Base `SKM` becomes "Republic of Sikkim" (rule 4), with socialist keys "Socialist Republic of Sikkim" (decision 0003: SKM had none) |
| YEM | `YEM_fork_kingdom` | `has_completed_focus = YEM_Free_Kingdom` and a social-conservative or authoritarian government | focus `YEM focus (Yemen).txt:994` ("we can now move onto the future as a Yemeni Kingdom"); YEM's own liberal and socialist keys stay in use. `YEM_kingdom` does not exist in KR | Mutawakkilite Kingdom of Yemen (KR, `YEM_proclaim_kingdom`). Base `YEM` becomes "Imamate of Yemen" (KR, `YEM_country_intro_header`); YEM has no authoritarian keys, so the base covers them |
| ALB | `ALB_fork_kingdom` | the country leader is `ALB_wilhelm_zu_wied` or `BUL_kyril_sakskoburggotski` | annexation 1068.b (`…Europe.txt:14539-14549`); KR's own `ALB_kingdom` (`ALB focus (Albania).txt:1835`) replaces the fork's when set | keys point to `$ALB_kingdom_<ideology>$` and `$ALB_kingdom$` |

Under each fork cosmetic, socialist keys point to the tag's own socialist names, and `_ADJ` is `$<TAG>_ADJ$`. `YEM_fork_kingdom`'s three liberal keys point to YEM's own liberal names, because the effect drops the cosmetic for those ideologies.

## Localisation-only fixes

- **TUN:** the base becomes "Beylik of Tunis" (KR, `TUN_moncef_bey_leader_desc`). No KR route removes the Bey, and TUN has no non-socialist ideology keys.
- **PTH:** `PTH_paternal_autocrat` and `PTH_national_populist` become "Kingdom of Pathanistan" (focus `PTH_rise_of_kingdom_of_pathanistan`).
- **BRI, CAT, BAS, TUS and LOM** (base and ideology keys): these keys only serve the republic. Monarchies of these tags get KR cosmetics (`TUS_monarchy`, `LOM_duchy`, `LOM_kingdom`) or do not exist. Each base becomes "Republic of X", and each authoritarian ideology "X State". BRI keeps KR's socialist "Commune of Brittany". CAT, BAS, TUS and LOM had no socialist keys, so they get "Socialist Republic of X", by rule 4 and decision 0003. `TUS_monarchy` and `LOM_kingdom` have no socialist keys, so a socialist government under them now falls back to these socialist names instead of the short base.
- **GAL, the non-Habsburg keys:** the democratic keys become "Republic of Galicia and Lodomeria" and the authoritarian ones "Galician State". KR's socialist "Union of Galicia and Lodomeria" stays.
- **`LOM_duchy`:** socialist keys `$LOM_<ideology>$`.
- **`GEO_TCU`:** "Transcaucasian Federation" (KR, `GEO_KR_gathering_storm_desc`).
- **`BRA_empire`, `ALB_kingdom`, `GEO_kingdom`:** each gets a base ("Empire of Brazil", "Kingdom of Albania", "Kingdom of Georgia") and `_DEF`, `_ADJ` = `$<TAG>_ADJ$`, and socialist keys `$<TAG>_<ideology>$`.
- **`MDR_DRAV`:** base "Republic of Dravida Nadu", socialist "Socialist Republic of Dravida Nadu", national populist "Dravidian State".
- **`HEJ_personal_union`:** "Kingdom of Hejaz", with socialist keys `$HEJ_<ideology>$`.
- **`NFA_state`:** socialist keys `$NFA$` / `$NFA_DEF$` (NFA has no socialist keys of its own), and `_ADJ` `$NFA_ADJ$`.
- **`SPA_carlists_kingdom`:** base "Kingdom of Spain" and `_DEF`, `_ADJ` "Spanish", socialist keys `$SPA_<ideology>$`.
- **`PUE_paternal_autocrat`:** "American Governorship of Puerto Rico". This is composed from KR's party name "Gobernación Americana (American Governorship)" (`PUE - Puerto Rico l_english.yml:40-41`).

The decision adds 424 keys: 382 new ones and 42 overrides of upstream keys. No existing fork key was changed.

## Left unchanged

- `SAF_socialist_civil_war`: KR drops it at focus `SAF_johannesburg_convention`.
- `SIA_Royalist` / `SIA_Parliament`: KR clears them (`common/on_actions/on_actions_Siam.txt:63-68`).
- `USA_ACW` ceasefire: KR tests the cosmetic later, so replacing it would break KR logic.
- POR: fully handled by decision 0001.
- `NOR_greater_norway`: a KR cosmetic. The safety rules forbid replacing it.
- VOL, IVO, SIE, BOT, UGA, MLW and EQG: KR allows colonial autonomy only for DEI, GEA and MAF, so these tags have no colonial situation. The premise of decision 0001, judgement call 8, was wrong. Their `paternal_autocrat` keys keep the short name until a separate decision.
- HAW: no second situation to tell apart.
- `OTT_client`: also used on JBS. A per-tag replacement would break the safety rules.
- BAY, NGF, FLA, BUK and NIC: player-only branches or no name source.

## Assumptions to confirm in game

1. A retired character fails `has_character`. KR relies on this as well (`NOT = { has_character = NOR_haakon_vii }`, `NOR focus (Norway).txt:1676`). If it is wrong, the five republic cosmetics (SWE, DEN, NOR, HOL, BEL) are never set, which leaves today's names; nothing breaks.
2. `has_cosmetic_tag = BEL` is false for a country without a cosmetic. If it were true for BEL itself, `BEL_fork_republic` would never be set.
3. Cosmetic flags: the copied flags show for the fork cosmetics.
4. Cosmetic colours: the owner tag's map colour is used when `common/countries/cosmetic.txt` has no entry.
5. `on_weekly_<TAG>` fires for the tag itself, not for dynamic copies. Copies are covered only by `on_ruling_party_change`.

## Known limits

- **IRQ:** al-Gaylani holds the authoritarian-democrat leader role under the Iraqi monarchy (`IRQ events (Iraq).txt:298-304`). While that party rules, `is_monarchy` is false and the map shows "Iraqi Republic". The approved trigger was kept. A character-based test would need a reliable marker for the monarchy, and none was found.
- **BEL:** if an annexation integration gives a Belgian tag KR's `BEL` cosmetic (`…Europe.txt:11229`, `:11523`), that cosmetic stays, with BEL's base name.
- **PRE and WAL** use `is_monarchy`, so a non-monarch leader under the crown would show the republic name. In the traced paths the monarch holds every non-socialist leader role.
