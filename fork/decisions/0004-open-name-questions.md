# 0004 — Open name questions from the backlog

**Status:** accepted and implemented on branch `backlog-names` (2026-11-28), Not tested in game.

## Context

Decision 0001 left about 37 names as open questions (`fork/backlog.md`, "Unresolved questions"). A read-only research pass in three regions (Americas and Europe; Africa and the Middle East with the German colonies; Asia and Russia) traced, for each one, the current keys, when the name is shown, and the mod text or history behind a proposal. The user approved the recommendations.

## Decision: renamed

| Key(s) | New name | Basis |
|---|---|---|
| `POL_commonwealth` | Commonwealth of the Communes Between the Seas | mod event text |
| `FER_GU` | Republic of Green Ukraine | mod option text |
| `MNT` base | Republic of Montenegro | mod option "Liberate a Montenegrin republic" |
| `TRV` socialist | Socialist Republic of Kerala | rule 4, mod place name |
| `KUM_zhongying` (all keys) | Xinjiang Provincial Government | rule 5, same as `KUM_xinjiang` |
| `SIC_ITA` base (shown only under socialist ideologies) | Socialist Republic of Italy | the mod's name for socialist Italy |
| `SPA_socialist` base, `_ADJ` | Spanish Republic, Spanish | the Spain tag's democratic name |
| `NEP_asal_hindustan` | Realm of Asal Hindustan; socialist keys point to Nepal's | mod idea name; rule 7 |
| `MDR` democratic / socialist / national populist | Republic of / Socialist Republic of Tamilakam; Tamil State | rule 4, mod place name |
| `CEY` | base Republic of Ceylon; Ceylonese State (authoritarian democrat, paternal autocrat); Sri Lankan State (national populist); Republic of Sri Lanka (social democrat); Socialist Republic of Lanka | rule 4 with the mod's three place names |
| `FER_army` | Far Eastern Government (new base, paternal autocrat, national populist) | mod event text |
| `FER_SIB` | base Siberian Federative Republic; Siberian State (national populist); Socialist Republic of Siberia | mod names; rule 4 |
| `IKH_bijadi`, `IKH_hithlaini_hasa`, `IKH_hithlaini_summan` | Emirate of Buraida / al-Hasa / Summan | rule 4 |
| `IKH_*_arabia` | "<Dynasty> Emirate of Arabia"; socialist keys point to `HEJ_ARA_*` | rules 6 and 7 |
| `CHI_insurgency` | MinGan Provisional Government | the mod's own long party name |
| `HUN` without a Habsburg cosmetic | Republic of Hungary (base, democratic); Hungarian State (authoritarian) | rule 4 |
| `ALG_national_populist` | Algerian State | rule 4, as "Syrian State" |
| `KDR` | State of Anatolian Kurdistan | mod text "the State of Kurdistan" plus the mod name |
| `JAM`, `TRI` | Republic of Jamaica / of Trinidad and Tobago, with socialist keys | rule 4; decision 0003 |
| `ANT`, `ANT_antilles`, `ANT_guyane` | Republic of Antilles-Guyane / of the Antilles / of Guyane, with socialist keys | rule 4; decision 0003 |
| `CUR_maarten` | Federation of Sint Maarten | mod option text "independent federation" |
| `BLR_GER` | explicit fallback keys to Belarus's names (no visible change) | rule 9 |

264 keys in all; every row is in `fork/data/country_names.tsv` with the basis "decision 0004".

## Decision: left unchanged

- `DEI` and `TRU`: historical colonial or official names.
- `QIE_government` ("Beijing Government"): the usual name for the Beiyang regime; "Republic of China" is already used by other tags.
- `UPC_united_china`: "United Provinces of China" already has a form word.
- `GRU` "circle" cosmetics: voting blocs in the Bavarian-crisis events, not map names.
- `APG_compromise_rebels`, `SPA_carlists`, `GOY_REB`: civil-war labels, as in decision 0001.
- `NFA_state`: "French State" is the official name of the Pétain regime.
- `SYR_SSNP`, `LEB`, `HEJ`, `LBA`, `PAL`: the mod's own names with a form word.

## Caveats

- `JAM` and `TRI` can also be Commonwealth realms (`CAN_is_commonwealth_tag`); the release as a puppet republic was judged more likely (rule 8).
- `CHI_insurgency` is never dropped before the end-game event, so "MinGan" stays even if the Left Kuomintang later holds Nanjing.

## Decision: German colonies

`MAF` ("German Central Africa") and `GEA` ("German East Asia") did not match their territory. MAF holds West, Central, East and South-West Africa (50 states at start; Angola and Mozambique can follow). GEA holds mostly South-East Asia (13 states) and the Pacific (14), with only two Chinese leaseholds. The user asked for more creative names that need not contain "German". Both names below are composed; they are not historical state names.

- **`MAF` and its seven ideology keys: "Federated Protectorates of Africa"** (`_DEF` "the Federated Protectorates of Africa"). "Protectorate" renders *Schutzgebiet*, the official German term for a colony; "Federated" reflects the mod's colonial federation and its Bundesrat. The form parallels the British "Federated Malay States".
- **`GEA`: "Government-General of Further India and the South Seas"** (`_DEF` with "the"). *Generalgouvernement* is the German form used for occupied territories in the First World War and suits the mod's admiralty-run jurisdiction; "Further India" (*Hinterindien*) and "the South Seas" (*Südsee*) are period terms for mainland South-East Asia and the Pacific colonies.
- The adjectives stay "Mittelafrikan" and "German East Asian", which the mod's texts use throughout. Event and focus texts that name "German East Asia" or "Mittelafrika" are not changed.

Rejected: "German Africa", "Colonial Federation of Mittelafrika", "Dominion of Mittelafrika", "Imperial Territory of Africa" and "Government-General of Africa" for MAF; "German Southeast Asia and the Pacific", "German Far East", "Government-General of the South Seas" and "Dominion of the South Seas" for GEA.
