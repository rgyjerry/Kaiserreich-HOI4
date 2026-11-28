# Backlog

Open work for the fork. Each item says what is unresolved and what would settle it. Check items against the current files before acting; this list can go stale after upstream updates.

## Script-level cases (country names)

Keys shared by situations that need different names. Rule 8 of `fork/conventions/naming.md` applied; a real fix needs a script change (usually a new or dropped cosmetic tag).

| Tag / key | Situations sharing the key | Current handling |
|---|---|---|
| SWE base | monarchy (default) and the junta window | "Kingdom of Sweden"; the junta shows it too |
| POR base / `POR_monarchy` | monarchy (start cosmetic) and a post-monarchy or recreated Portugal | Kingdom on the cosmetic, "Portuguese Republic" on the base; check that every monarchy path sets the cosmetic |
| DEN base | monarchy and a post-monarchy gap | "Kingdom of Denmark" |
| NOR base, `NOR_greater_norway` | monarchy and a possible monarchy removal | "Kingdom of Norway" |
| HOL base | kingdom, republic and the VNH dictatorship | unchanged ("Netherlands") |
| BEL base | kingdom and Belgian Republic | unchanged ("Belgium") |
| ALB base | Republic of Albania and the principality (Wied / Kyril) | "Republic of Albania" |
| YEM, `YEM_kingdom` | Imamate and Mutawakkilite Kingdom; `YEM_kingdom` has no keys | unchanged |
| GEO_TCU | Transcaucasian Federation and the Georgian kingdom | unchanged ("Transcaucasia") |
| BAY, NGF | monarchy (Rupprecht) and republic; would need `BAY_monarchy`, `NGF_monarchy` | unchanged |
| PRE base | Kingdom of Prussia and a possible republic | "Kingdom of Prussia" |
| IRQ | kingdom and republic | unchanged |
| TUN | Beylik and republic | unchanged |
| SKM | kingdom and republic release options | unchanged |
| PTH | republic and the kingdom path (paternal autocrat, national populist) | base "Republic of Pathanistan"; kingdom keys not added |
| BUK base | emirate and the republic branch | "Emirate of Bukhara" |
| SIA_Royalist / SIA_Parliament | civil-war sides and later Thailand variants | unchanged |
| USA_ACW / USA_ACW_macarthur | civil-war government and a permanent ceasefire | unchanged; a ceasefire leaves "United States Federal Government" |
| SAF_socialist_civil_war | the Second Rand Revolt and the socialist state after victory | "Provisional Revolutionary Government"; the cosmetic should be dropped on victory |
| VOL, IVO, SIE, BOT, UGA, MLW, EQG `paternal_autocrat` | colonial administration and an independent state | paternal autocrat keeps the short name |
| FLA, WAL, BRI, CAT, BAS, TUS, LOM | monarchy and republic share ideologies | unchanged |
| GAL (non-Habsburg) | kingdom and republic | unchanged; only `GAL_habsburg` is a kingdom |
| NIC syndicalist | starting revolutionary government and a later socialist state | "Socialist Republic of Nicaragua" |
| HAW, PUE `paternal_autocrat` | independent government and US territory | no territory name added |
| OTT_client | used by both Oman and Sudan | no keys; would need a per-tag cosmetic |
| BRA_empire, ALB_kingdom, GEO_kingdom | no base or socialist keys | unchanged; check what the engine shows |

## In-game tests

On 2026-11-28 the user played with the branch and reported no problems; which of the checks below that covered was not recorded.

1. **Override precedence.** Does `localisation/replace/` override KR's own keys, not only vanilla ones? Start a game and check Sweden ("Kingdom of Sweden"), Yunnan ("Yunnan Provincial Government") and Mittelafrika ("German Central Africa") on the map and in the diplomacy screen.
2. **Cosmetic fallback.** For a cosmetic with no keys, does the engine fall back to the owner tag's names (the assumption behind the `$TAG_*$` keys)? Check Portugal at start (`POR_monarchy`, "Kingdom of Portugal") and Persia (`PER_monarchy`, "Sublime State of Persia").
3. **Swiss flag cosmetics** (`SWI_cross`, `SWI_shield`, `SWI_sunburst`, `SWI_tricolour`, `SWI_tricolour_gear`): the name still reads "Swiss Confederation" after a flag change.
4. **Subject mode.** A Chinese warlord as a subject shows "<Region> Provincial Government".
5. **Spot checks on the map:** Brazil, Bulgaria ("Tsardom of Bulgaria"), Mongolia ("Bogd Khanate of Mongolia"), Tibet ("Ganden Phodrang"), Greece ("Hellenic Republic"), Serbia ("Serbian Republic"), the German military administration in France.
6. **`_DEF` in sentences.** Read a few event and news texts that use `[GetNameDef]`, including names without an article ("German Central Africa").

## Unresolved questions

- German colonies `MAF` and `GEA`: new names under discussion (decision 0004, last section).
- Small gaps found in the 0004 research: `MDR_DRAV` ("Dravida Nadu") has no form word; `HEJ_personal_union` has only a bare "Hejaz"; `NFA_state` and `SPA_carlists_kingdom` have no socialist keys.
- Dead or orphan keys left in place: `LIB_GER_subject`, `TRK_subject_RUS`, upstream `FRP_governorate_paternal_autocrat*`. Decided on 2026-11-28 to leave them: nothing shows them, and removing an upstream key is not possible from an override file.
- The audit lists 118 name keys (as of decision 0004) that still lack a government-form word; most are the cases above, descriptors kept on purpose, or minor cosmetics (run `python3 -I fork/tools/audit_country_names.py --short`).
