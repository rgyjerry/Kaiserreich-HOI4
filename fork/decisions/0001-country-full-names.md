# 0001 — Full official country names

**Status:** accepted and implemented on branch `country-full-names` (2026-11-28). The user played with it in game on 2026-11-28 and reported no problems. The socialist form in rule 4 was changed by `0002-socialist-name-form.md`.

## Context

Kaiserreich shows many countries on the map by their short name ("Sweden", "Yunnan Clique", "Mittelafrika"), while the full official name often sits only in the `_DEF` key or nowhere. Some keys are plainly wrong: typos, slogans or status descriptors used as names, orphan keys under a misspelt cosmetic, and `$REF$`s to undefined keys. A research pass over every tag, cosmetic tag, civil war and formable produced a list of proposals, all of which were approved together with the rules in `fork/conventions/naming.md`.

## Decision

1. Show the full official name on the map, with name and `_DEF` changed together.
2. Implement it as localisation only, in one override file: `localisation/replace/zz_fork_country_names_l_english.yml`. No upstream file is edited and no script is changed.
3. Apply the naming rules in `fork/conventions/naming.md` (mod text first, then history, then the scheme).
4. Where one key serves situations that need different names, follow rule 8 of the conventions and record the case in `fork/backlog.md`.
5. Give the cosmetic tags that have no name keys explicit keys equal to the current fallback.

The full list of keys, with old value, new value, basis, confidence and new-key flag, is `fork/data/country_names.tsv`.

## Rationale

- An override file in `localisation/replace/` survives upstream updates: upstream files merge cleanly, and the audit tool shows when an upstream rename collides with an override.
- `$REF$`s for the cosmetic fallbacks keep those cosmetics in step with the owner tag, including the fork's own renames.
- Localisation-only changes cannot break game logic; the worst failure is a wrong name, which the TSV and audit make easy to find.

## Evidence

- Every overridden key was checked against the current KR 1.7.2 localisation; keys that do not exist upstream are flagged `new_key = yes` in the TSV.
- Start-of-game cosmetic tags were read from `history/countries/*.txt` (e.g. `POR_monarchy`, `SAF_union`, `PER_monarchy`, `AUS_empire`, `ICE_DEN`), which decides which key is shown at game start.
- Mod-attested names are cited in the TSV by key and `file:line`.

## Judgement calls

These go beyond a literal reading of the approved list; each can be reversed by editing the override file.

1. **Portugal.** The start state carries the `POR_monarchy` cosmetic, which had no keys. "Kingdom of Portugal" is set on `POR_monarchy`, and the base `POR` becomes "Portuguese Republic", so the republic that follows a dropped monarchy is not shown as a kingdom.
2. **South Africa.** The start state uses `SAF_union` ("Union of South Africa"), so the base `SAF` is the post-Union state: "Republic of South Africa", as the mod itself writes it.
3. **Inspector Generalships.** `GXC_SCPC_NPA`, `YUN_SCPC_UPC` and `SHX_NCPC` become "Southeast / Southwest / Northwest China Political Council", matching their KMT-aligned twins and the `SCPC`/`NCPC` in the key names. Adjectives follow ("SCPC", "NCPC").
4. **Warlord regions.** Anqing → "Anhui Provincial Government" (Anqing was Anhui's capital); Ma Clique → "Gansu Provincial Government" (capital Lanzhou); Liangguang and Fengtian keep their own names. Two distinct regimes inside warlord tags keep a name of their own: Shandong's national-populist "Shangqing Heavenly Kingdom" and Shanxi's authoritarian-democrat "Guominjun Government".
5. **Existing mod names with a form word stay** (e.g. "Iskolat Republic", "Swedish Commune", "North German Federation", "Federated Syndicates of Bolivia", "Darqawi Sultanate of Morocco"), unless they were a bug or a descriptor.
6. **Name/`_DEF` mismatches** are resolved towards the `_DEF` (e.g. "Socialist Republic of Croatia", "Russian Democratic Federative Republic", "Dahomey Popular Republic" rather than the research's "People's Republic of Dahomey").
7. **Territory names skipped.** "Territory of Hawaii" and "Territory of Puerto Rico" for the paternal-autocrat government were not added: both tags can hold that government while independent (Hawaii starts with it).
8. **Colony-versus-independent tags** (BOT, IVO, EQG, SIE, UGA, VOL, MLW) keep their current short name for `paternal_autocrat`, which the colonial administration shares, while the other ideologies get the scheme names.
9. **Monarchic names do not leak to socialist governments.** Where a monarchic base or cosmetic had no socialist keys, socialist keys were added: references to the owner tag's socialist names for cosmetics, and scheme names for SIC, SRD, EMI, SAU, MYS, NEP and `PAP_rome`.
10. **Socialist gaps on renamed republics** (e.g. CHL, CUB, HAI, GUA, COS, ARG) were left to the new base "Republic of X"; no socialist names were invented for them. Reversed by decision 0003.
11. **Galicia–Lodomeria.** Only `GAL_habsburg` becomes a kingdom; the non-Habsburg keys stay, because that state may be a republic.
12. **`OTT_client`** stays without keys: both Oman and Sudan use it, so no single fallback fits.
13. **`SAF_socialist_civil_war`** becomes "Provisional Revolutionary Government", which fits both the revolt and the state after victory.
14. **British India and the Princely Federation under socialism** use the mod's socialist pattern for India (references to `HND_*`, "Bharatiya People's Republic").
15. **`ZIM_zambesia`**: only the base becomes "Central African Federation" (it clashed with ZAM's "Zambesia"); its ideology names ("Zambesian Federation", "Zambesian Commune") stay.
16. **Togo.** Base "Togolese Republic" (the mod's `_DEF`), socialist "Socialist Republic of Togo" (scheme).
17. **Bhutan** (added after the first pass). The base becomes "Kingdom of Bhutan", with "Socialist Republic of Bhutan" for socialist governments. The Zhabdrung state (`BHU_DRUK`, set by a decision) had keys only for three authoritarian ideologies, so every other government fell back to the base. It now has the base "Druk Empire", the mod's own name for it, and its socialist keys point to Bhutan's, as for `PER_monarchy`.

## Rejected alternatives

- **Editing upstream localisation files**: every upstream update would conflict.
- **Script changes** (new cosmetic tags for kingdom/republic splits, dropping a cosmetic on a socialist victory): out of scope; listed in the backlog.
- **"Imperial State of Iran"** for the Iranian monarchy: "Sublime State of Iran/Persia" matches the Qajar-era form the mod already uses.
- **"Mittelafrika Colonial Federation"** and **"Deutsch-Mittelafrika"**: replaced by the English "German Central Africa", which the mod's own lore uses. Later replaced by "Federated Protectorates of Africa" (decision 0004).
- **"Socialist Federation of Yugoslavia"**: the existing `_DEF` "Socialist Federal Republic of Yugoslavia" was kept.
- **Keeping "X Clique"** for warlords: a clique is a faction, not a state; the provincial-government form also reads correctly in subject mode.
