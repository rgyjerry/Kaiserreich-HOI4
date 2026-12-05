# 0022 — The Finnish king leads the Free City of Saint Petersburg once the Kingdom of Finland is gone

**Status:** accepted and implemented on branch `spb-finnish-king` (2026-12-05). Not tested in game.

## Context

The Free City of Saint Petersburg (`SPB`, decision 0015) is released by the Treaty of Moscow. It is led by Pyotr Dolgorukov, moved from Russia, under a market-liberal government with elections.

The user wanted Finland's pre-war king to lead the city instead, if the Kingdom of Finland has collapsed. While the kingdom still exists, Dolgorukov stays.

KR 1.7.2:
- **The kings.** The king at the start is Fredrik Kaarle I (`FIN_friedrich_karl_von_hessen_kassel`). His son Wolfgang (`FIN_wolfgang_von_hessen_kassel`) succeeds him as "Väinö I". Both are monarchs (`set_character_as_monarch`), and their country-leader role is authoritarian democrat.
- **Fredrik Kaarle's death.** On day 1609, about the end of May 1940, `finland_events.129` kills Fredrik Kaarle, whether or not he still reigns, and names Wolfgang "Väinö I".
- **The kingdom marker.** The Kingdom of Finland is marked by the cosmetic `FIN_monarchy`. It is set in Finland's history. Two things drop it:
  - the 1936 revolution events (`finland_events.13`, `.15`, `.18`: socialists, the Lapua movement or the military);
  - `FIN_puppet_setup`, for a puppet whose leader is not a monarch.
- **After a collapse.** The revolutions do not retire or kill the kings; they only stop leading.

## Decision

Choices by the user (2026-12-05, all as recommended):
- **Kingdom gone** (`fork_spb_finnish_kingdom_gone`, `common/scripted_triggers/zz_fork_treaty_of_moscow_triggers.txt`): Finland does not exist, or has no `FIN_monarchy` cosmetic.
- **Crowning** (`fork_spb_crown_finnish_king`, in `common/scripted_effects/zz_fork_treaty_of_moscow_effects.txt`):
  - The king is Fredrik Kaarle I if he is alive, otherwise Väinö I.
  - He moves to the city and is promoted as authoritarian democrat.
  - The city's ruling party becomes authoritarian democrat. Elections stay allowed.
- **When it is checked:**
  - when the treaty releases the city, after Dolgorukov has been moved (`fork_tom_release_states`);
  - every week for the city (`common/on_actions/zz_fork_spb_on_actions.txt`), so a kingdom that collapses later also counts.
- **Each king is crowned once.** A flag records each crowning, so a later election that removes the king's party is not overridden.
- **Succession.** If Fredrik Kaarle reigned in the city and dies, Väinö I succeeds him there, but only while the city is still governed by authoritarian democrats.
- **Name.** It stays "Free City of Saint Petersburg".
- **Fallback.** If both kings are dead, Dolgorukov keeps leading.

`fork/tools/check_fork_cosmetics.py` no longer reads `promote_character = <ideology>` as a character reference.

## Open points

- At the city's next election (every 48 months) the authoritarian democrats, at 6% popularity, may lose power. The king would then stop leading. This is how KR treats elections; it was not changed.
- Untested: `set_nationality` and `promote_character` on a king who no longer leads Finland. This follows KR's own pattern, for example in `annexations_reset_danubian_characters`.
