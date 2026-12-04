# 0014 — Game rule: a stronger AI Russia

**Status:** accepted and implemented on branch `stronger-russia-rule` (2026-12-04). Not tested in game.

## Context

The user wanted AI Russia (`RUS`) to stay a strong opponent for a German player, as a game-setting option. In play, an AI Russia with KR's custom difficulty "Strengthen the Russian Republic" at its highest step first beat its neighbours, then collapsed against the Reichspakt. Its pool of available manpower was empty under "Scraping the Barrel" (factory output −40%), it had about 12% of the rubber its production lines needed, so its mechanised equipment, medium-plane and heavy-bomber lines produced nothing, and it had very few planes.

The custom difficulty modifier `diff_strong_ai_generic` (`common/modifiers/00_static_modifiers.txt`) gives morale, core attack and defence, planning, production efficiency, −30% resource-shortage penalty, research and fuel bonuses. It adds no manpower, resources, factory output or aircraft, so it does not reach these causes.

At the 1936 start (KR's `history/states`), Russia owns 104 states, none with infrastructure 5 (298 levels short of 5 in all), 33 military and 50 civilian factories, and about 233 free shared building slots counted from the state categories alone (technology bonuses not counted).

## Decision

The user accepted these choices:

1. **A new fork game rule** `fork_stronger_russia` ("Stronger Russia"), in KR's group "Country Paths - Eastern / Southeast Europe & Central Asia" next to `RUS_aftermath`. Options: `DEFAULT` (off), `FORK_STRONGER_RUSSIA_STRONG`, `FORK_STRONGER_RUSSIA_VERY_STRONG`. The two "on" options disable achievements. It stacks with the custom difficulty setting, which is unchanged.
2. **Only for an AI Russia**: nothing happens when a player controls `RUS` at the start.
3. **Contents**, applied once on the first day. The values are the user's: higher than first proposed.

| | Strong | Very Strong |
|---|---|---|
| Infrastructure | 5 in every owned state | 5 in every owned state |
| Civilian factories | +50 | +90 |
| Military factories | +50 | +90 |
| National spirit | "Russian Rearmament" | "Total Russian Rearmament" |
| `conscription_factor` | +0.40 | +0.75 |
| `industrial_capacity_factory` | +0.25 | +0.50 |
| Rubber | +100 (25 in each Ural state) | +200 (50 in each) |
| Coal | +76 (19 in each) | +136 (34 in each) |
| AI `equipment_production_factor`, fighter | +50 | +100 |

   - Factories go one civilian and one military per pass to a random owned and controlled European state (`is_on_continent = europe`) with a free shared slot; when European slots run out, to any owned state. Free slots limit the total, so fewer may be placed.
   - The Ural states for resources are 398 Perm, 653 Ekaterinburg, 572 Chelyabinsk and 651 Ufa, far from the western front.
   - Coal is sized at about 0.75 per added factory, the energy cost per factory once the base-game cap `ENERGY_COST_CAP = 6.6` (with `RESOURCE_TO_ENERGY_COEFFICIENT = 9.0`) is reached.
4. **Not done**: stopping the AI from spreading its army over distant fronts (Finland, the Balkans). AI deployment cannot be steered reliably from script.

## Mechanism

- `common/game_rules/zz_fork_stronger_russia_rules.txt`: the rule.
- `common/on_actions/zz_fork_stronger_russia_on_actions.txt`: `on_startup` (global scope), guarded by the global flag `fork_stronger_russia_applied`, `country_exists = RUS` and `RUS = { is_ai = yes }`, calls the effect inside `RUS = { }`. Decision 0008's fix showed that a scripted effect needs a country scope there.
- `common/scripted_effects/zz_fork_stronger_russia_effects.txt`:
  - `fork_stronger_russia_apply`: `set_building_level` infrastructure 5 in every owned state (no level check is needed, as 5 is KR's `state_max`); `add_ideas`; `add_resource` with `state =` as in KR's focuses; the factory counts in the country variables `fork_srus_civ` and `fork_srus_mil`.
  - `fork_stronger_russia_add_factories`: a `while_loop_effect` that places the factories with `add_building_construction` and `instant_build = yes`, then clears the variables.
- `common/scripted_triggers/zz_fork_stronger_russia_triggers.txt`: `fork_stronger_russia_state_has_slot` (state controlled by `RUS`, `free_building_slots` for `industrial_complex` > 0 with `include_constructions = yes`; military and civilian factories share slots).
- `common/ideas/zz_fork_stronger_russia_ideas.txt`: the two national spirits, with KR's picture `RUS_the_russian_cause` and `removal_cost = -1`. This is the fork's first file in `common/ideas/`; `AGENTS.md` now lists it.
- `common/ai_strategy/zz_fork_stronger_russia.txt`: two strategies for `original_tag = RUS`, enabled by the matching spirit. They add to KR's own Russian strategies, which include a fighter factor of −20 in one of KR's plans.
- Text: `localisation/replace/zz_fork_stronger_russia_l_english.yml`.
- `fork/tools/check_fork_cosmetics.py`: `include_constructions`, `instant_build` and `is_ai` added to its list of engine keywords. They are documented in the base game's `documentation/` (`instant_build` is used by KR), and the checker reported them as undefined.

## Checks done

- Every effect, trigger and modifier name is in the base game's documentation or used by KR; `coal` is a base-game resource; the four Ural states and the idea picture exist in KR 1.7.2; the rule group exists.
- Braces balance; script files are ASCII with CRLF line ends; the localisation file is UTF-8 with BOM and CRLF.
- `check_fork_cosmetics.py` reports 0 problems.

## Untested assumptions

- `is_ai` is already true or false for the right country when `on_startup` runs.
- `set_building_level` builds infrastructure at once (KR uses it for infrastructure; decision 0008's use is still untested).
- With `instant_build = yes` and `include_constructions = yes`, each factory fills its slot before the next pass checks for free slots, so no factory is lost to a full state.
- The custom difficulty and these spirits stack as plain additions.
