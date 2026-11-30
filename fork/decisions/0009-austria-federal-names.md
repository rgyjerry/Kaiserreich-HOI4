# 0009 — Names of the federalised Austria-Hungary

**Status:** accepted and implemented on branch `austria-federal-names` (2026-11-30). Not tested in game.

## Context

KR 1.7.2 has two federal outcomes for Austria-Hungary (`AUS_guide`, `common/national_focus/AUS focus (Austria).txt`). Both follow the 1937 Ausgleich, in which the Crownlands are favoured over Hungary, Hungary is defeated, and the new Crownlands are released:

| 1936 election winner | Focus | Cosmetic | Name before this decision |
|---|---|---|---|
| Sozialdemokratische Arbeiterpartei | Nations within a State (`AUS_austro-marxism`) | `AUS_danubia` | Danubian Federation (non-socialist), Danubian Republic of Councils (socialist), short "Danubia" |
| Christlichsoziale | A Federation of Equals (`AUS_united_states`) | `AUS_united_states` | United States of Greater Austria (every ideology; socialist keys added in decision 0001) |

Austria starts with Karl as monarch (`set_character_as_monarch`, `history/countries/AUS - Austria.txt`). Neither federal focus line removes him.

## Decision

1. **Danubian path:** every non-socialist ideology of `AUS_danubia` becomes "Danubian Confederation" ("the Danubian Confederation"). This is the user's choice; the name follows Kossuth's 1862 Danubian Confederation plan. The socialist name "Danubian Republic of Councils", the short base "Danubia" and the adjective "Danubian" are kept.
2. **Focus title fix:** decision 0001 had overridden the base key `AUS_united_states` with "United States of Greater Austria". That key is also the title of the focus "A Federation of Equals", which therefore showed the country name. Every ideology of the cosmetic has its own key, so the base is never shown as a name. The fork's base and base `_DEF` overrides are removed, and KR's focus title returns.
3. **Greater Austria path:** every non-socialist ideology of `AUS_united_states` becomes "Imperial Danubian Federation" ("the Imperial Danubian Federation"). This is the user's choice, made after weighing it against "Greater Danubian Federation":
   - "Greater" belonged to "Austria" in Popovici's plan, and there is no lesser Danubia;
   - "Imperial" sets this crown-centred federation apart from the Social Democrats' Danubian Confederation;
   - the emperor stays on this path.

   Under rule 7 a socialist government must not carry a monarchic name, so the three socialist keys take KR's own socialist Danubian name, "Danubian Republic of Councils". The adjective is unchanged: the cosmetic has no `_ADJ` key, so it is still "Austrian".

## Files

- `localisation/replace/zz_fork_country_names_l_english.yml`: 14 new keys for `AUS_danubia` and 14 for `AUS_united_states` (non-socialist ideologies and `_DEF`); the six socialist `AUS_united_states` keys from decision 0001 changed; the two `AUS_united_states` base keys removed.
- `fork/data/country_names.tsv`: the same rows added and removed. `audit_country_names.py` reports 0 override problems.
