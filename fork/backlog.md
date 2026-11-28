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
| BHU, `BHU_DRUK` | kingdom and the Zhabdrung state; `BHU_DRUK` lacks base and socialist keys | unchanged; Zhabdrung state name still unknown |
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

1. **Override precedence.** Does `localisation/replace/` override KR's own keys, not only vanilla ones? Start a game and check Sweden ("Kingdom of Sweden"), Yunnan ("Yunnan Provincial Government") and Mittelafrika ("German Central Africa") on the map and in the diplomacy screen.
2. **Cosmetic fallback.** For a cosmetic with no keys, does the engine fall back to the owner tag's names (the assumption behind the `$TAG_*$` keys)? Check Portugal at start (`POR_monarchy`, "Kingdom of Portugal") and Persia (`PER_monarchy`, "Sublime State of Persia").
3. **Swiss flag cosmetics** (`SWI_cross`, `SWI_shield`, `SWI_sunburst`, `SWI_tricolour`, `SWI_tricolour_gear`): the name still reads "Swiss Confederation" after a flag change.
4. **Subject mode.** A Chinese warlord as a subject shows "<Region> Provincial Government".
5. **Spot checks on the map:** Brazil, Bulgaria ("Tsardom of Bulgaria"), Mongolia ("Bogd Khanate of Mongolia"), Tibet ("Ganden Phodrang"), Greece ("Hellenic Republic"), Serbia ("Serbian Republic"), the German military administration in France.
6. **`_DEF` in sentences.** Read a few event and news texts that use `[GetNameDef]`, including names without an article ("German Central Africa").

## Unresolved questions

- Names the research left as open decisions, unchanged for now: ANT, JAM, TRI, CUR_maarten, CEY, MDR ("Tamilakam"), TRV socialist ("Kerala"), NEP_asal_hindustan, POL_commonwealth, GEA, DEI, QIE_government ("Beijing Government"), CHI_insurgency, FER_army, FER_SIB, FER_GU, KDR, MNT base, SYR_SSNP, LEB socialist, HEJ syndicalist, TRU, ALG national populist ("Dzayir"), LBA socialist, PAL, BLR_GER, GOY_REB, APG_compromise_rebels, SPA_carlists, SPA_socialist base ("Iberia"), NFA_state for liberal ideologies, SIC_ITA, HUN base, IKH, UPC_united_china, GRU circle cosmetics, KUM_zhongying.
- Optional socialist names for renamed republics (CHL, CUB, HAI, GUA, COS, ARG, …): currently they show "Republic of X".
- Dead or orphan keys left in place: `LIB_GER_subject`, `TRK_subject_RUS`, upstream `FRP_governorate_paternal_autocrat*`.
- The audit lists 197 name keys that still lack a government-form word; most are the cases above, descriptors kept on purpose, or minor cosmetics (run `python3 -I fork/tools/audit_country_names.py --short`).
