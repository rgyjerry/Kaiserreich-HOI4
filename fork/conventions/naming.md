# Country naming conventions

Living rules for country names shown on the map and in text. Decision records: `fork/decisions/0001-country-full-names.md` and later (0005 covers the script-level cosmetics).

## How the game picks a name

- With a cosmetic tag `C`: `C_<ruling ideology>`, else `C`. Without one: `<TAG>_<ideology>`, else `<TAG>`.
- `_DEF` is the in-sentence form ("the Kingdom of Sweden"); `_ADJ` is the adjective.
- Ideologies: `totalist`, `syndicalist`, `radical_socialist` (socialist); `social_democrat`, `social_liberal`, `market_liberal`, `social_conservative` (democratic); `authoritarian_democrat`, `paternal_autocrat`, `national_populist` (authoritarian).
- A cosmetic tag with no keys at all is assumed to fall back to the owner tag's names (still to be confirmed in game; see the backlog).
- A base key also shows for every ideology that has no key of its own, so changing a base changes all of those ideologies.

## Rules

1. **Full official name on the map.** The map name carries a government-form word (Republic, Kingdom, State, Federation, …), not just the short country name.
2. **Name and `_DEF` move together.** `_DEF` = "the " + name, unless the name takes no article (e.g. "German South West Africa", "Portuguese Angola").
3. **Sources, in order:** the mod's own text (an existing `_DEF`, lore, other keys of the same tag), then history, then the scheme below. Existing mod names that already carry a form word stay, unless they are a bug or a status descriptor.
4. **Scheme where the mod gives no lore:**
   - democratic ideologies: "Republic of X";
   - authoritarian ideologies: "X State";
   - socialist ideologies: "Socialist Republic of X", where X is the place name, not an adjective ("Socialist Republic of the Congo", not "Congolese Socialist Republic"), or the mod's existing socialist name for that country (see `fork/decisions/0002-socialist-name-form.md`);
   - polities with a traditional ruler: "Kingdom/Sultanate/Emirate of X";
   - colonies: their historical official colonial name.
5. **Chinese warlords:** "<Region> Provincial Government", with the base key and every ideology key set to the same string, because subject (governorate) mode may show the base key. Distinct regimes inside a warlord tag keep their own name.
6. **Arabian dynastic names** keep the dynasty and add the form word: Hashemite Kingdom of Arabia, Rashidi Sultanate of Arabia, Subhani Sultanate of Arabia, Kingdom of Saudi Arabia.
7. **Monarchic names must not leak.** When a base or cosmetic name is monarchic, give the socialist ideologies their own keys, so a socialist government is not shown as a kingdom.
8. **Shared keys (no script changes).** When one key serves situations that need different names: if the other situation is a rare branch, use the name right for the default situation; if they are comparably likely, leave the key unchanged. Record each case in `fork/backlog.md`.
9. **Cosmetic tags with no keys** get explicit keys equal to the current fallback (`$TAG_<ideology>$`, `$TAG$`), so the display does not change and later renames follow.
10. **Script-level fixes use fork cosmetics.** Where a shared key cannot be fixed by localisation alone, a fork cosmetic `<TAG>_fork_<x>` is set by script (decision 0005). It is set only when the country has no cosmetic at all and is not socialist, and the script drops only its own cosmetic. It never replaces a KR cosmetic. Run `python3 -I fork/tools/check_fork_cosmetics.py` after any change or upstream update.
