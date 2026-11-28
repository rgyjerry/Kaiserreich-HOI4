# 0002 — Socialist name form: "Socialist Republic of X"

**Status:** accepted and implemented on branch `country-full-names` (2026-11-28). Amends the socialist line of rule 4 in `fork/conventions/naming.md`, set by decision 0001.

## Context

Decision 0001 named socialist governments without mod lore "X Socialist Republic" (e.g. "Congolese Socialist Republic"). The override file ended up mixing two forms (counting name keys, not `_DEF`): 104 keys in that form (93 from the scheme, 11 copied from the mod's own names) and 44 already in the form "Socialist Republic of X". The user prefers "Socialist Republic of X".

## Decision

1. Scheme names for socialist ideologies use "Socialist Republic of X", where X is the place name.
2. X keeps the place the 0001 name already used; only the word order changes (e.g. "Arabian" becomes "Arabia", "Modenese" becomes "Modena", "Sicilian" becomes "Sicily"). Places that take an article keep it: "Socialist Republic of the Congo", "Socialist Republic of the Ivory Coast".
3. Names the mod itself writes stay as they are, for example "Norwegian Socialist Republic", "Colombian Socialist Republic", "Tripolitanian Socialist Republic" and "Russian Socialist Federative Republic", as rule 3 of the conventions keeps mod names that carry a form word.

## Scope

30 names on 93 keys, plus their 93 `_DEF` keys: every key whose basis in `fork/data/country_names.tsv` is the rule 4 scheme. The TSV rows now hold the new values.

## Rationale

- The place name avoids awkward or invented adjectives ("Bechuana", "Equatoguinean", "Bissau-Guinean").
- It matches the democratic scheme "Republic of X", and the 44 keys already in that form.
- Keeping the mod's own names preserves its lore, as 0001 did for other forms.

## Rejected alternative

- **Renaming the mod's own socialist names as well**: these are lore names, not scheme output.
