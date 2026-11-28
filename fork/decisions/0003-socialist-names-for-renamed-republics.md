# 0003 — Socialist names for renamed republics

**Status:** accepted and implemented on branch `backlog-names` (2026-11-28). Reverses judgement call 10 of decision 0001.

## Context

Decision 0001 gave many tags a full base name ("Republic of Chile", "State of Assam") but no socialist keys, because it would not invent socialist names. A socialist government of such a tag therefore showed the base name, for example "Republic of Chile" or "State of Assam". Decision 0002 fixed the scheme form as "Socialist Republic of X", so the gap can now be filled by rule rather than by invention.

## Decision

1. Every tag whose base name the fork changed to a republic, state, federation or commonwealth form, and which had no socialist keys at all, gets `totalist`, `syndicalist` and `radical_socialist` keys (with `_DEF`) reading "Socialist Republic of X". X is the tag's short place name (e.g. "Czechia", "the Sudan", "Jammu and Kashmir", "Curaçao and the Antilles").
2. INS and URG already had `totalist` and `syndicalist` names from the mod ("Nusantara Communes", "Uruguayan Social Republic"); only `radical_socialist` was missing, and it now points to the tag's syndicalist name.
3. NFA is left out: its names are part of the open research in `fork/backlog.md`.

## Scope

45 tags, 262 keys. All rows are in `fork/data/country_names.tsv` with the basis "socialist gap of a renamed republic" or "same as the tag's syndicalist name".

## Rationale

- A socialist government shown as "Republic of X" or "X State" is the same leak that rule 7 prevents for monarchies.
- Cosmetic tags take precedence, so a tag whose script sets its own socialist cosmetic is unaffected.
