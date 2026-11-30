# 0007 — Faster automatic recovery from Black Monday

**Status:** accepted and implemented on branch `black-monday-faster` (2026-11-30). Not tested in game.

## Context

With the game rule "Black Monday Card Game" set to "Card Game Disabled", Germany's Black Monday idea steps down on its own. In KR 1.7.2:

- The crash comes 34 days after the start (about 4 February 1936). Black Monday starts at level 5 and rises one level every 10 days. It reaches level 10 in about late March 1936 (`GER_black_monday_escalation`, `common/decisions/GER decisions (Germany).txt`).
- `germany_black_monday_events.4` then gives `GER_disabled_black_monday_10` for 180 days. Each level from 10 to 3 adds the next one for 150 days in its `on_remove` (`common/ideas/GER ideas (Germany).txt`). Level 2 ends the chain.
- In total that is 180 + 8 × 150 = 1,380 days, so recovery is complete in about January 1940.
- A drawn card game uses the same chain: `GER_change_black_monday_to_passively_removable` (`common/scripted_effects/GER effects (Germany).txt`) gives the current level for 150 days.

The user wanted full recovery by March 1938.

## Decision

Every stage lasts 78 days: level 10 (instead of 180), levels 9 to 2 (instead of 150), and the drawn-game entry level. 9 × 78 = 702 days, so recovery is complete in about late February 1938. Even stages were chosen over keeping the first 180 days or copying the card game's rising turn lengths. The draw path shares the faster chain (the user's choice: a draw already means "stop playing, recover passively").

The modifiers of each level are unchanged.

## Effects checked before the change

Each disabled level sets `GER_economic_health` to minus its level. KR gates these by that value, so they now unlock earlier (dates for a 1936 start):

| Condition | Before | After | Content |
|---|---|---|---|
| health ≥ −8 | Feb 1937 | Aug 1936 | focus Construct the Propaganda Machine |
| health ≥ −7 | Jul 1937 | Nov 1936 | focuses Pursue Imperial Self-Sufficiency, Expand the Kaiser Wilhelm Society, Vitalise Heavy Industry, Reward Loyal Trade Unions, Deport Ringleaders to the Commune, The Victory of Democracy |
| health ≥ −6 | Dec 1937 | Jan 1937 | focuses Sekretariat für Preisüberwachung, Development of Affordable Commodities; Russian decision Buy Up Roubles |
| health ≥ −5 | May 1938 | Apr 1937 | focuses Regime of the Red General, Die Konservative Revolution, Expand Colonial Budgets |
| health > −3 | Aug 1939 | Dec 1937 | AI weight of four economic focuses only |
| removed | Jan 1940 | Feb 1938 | — |

Not affected:
- `GER_has_black_monday` and `QIE_GER_has_lessened_black_monday` test only the card game's `GER_black_monday_N` ideas, not the disabled ones. They already read "no Black Monday" when the card game is disabled, as in KR.
- No event is timed by the date of recovery.

## Upstream edits

HOI4 cannot override a single idea, event or scripted effect from another file. Each changed line ends with `# fork 0007`:

- `common/ideas/GER ideas (Germany).txt`: 8 × `days = 150` → `78`, in the `on_remove` of `GER_disabled_black_monday_10` … `_3`;
- `events/GER events (Germany Domestic).txt`: 2 × `days = 180` → `78` in `germany_black_monday_events.4` (the effect and its tooltip);
- `common/scripted_effects/GER effects (Germany).txt`: 9 × `days = 150` → `78` in `GER_change_black_monday_to_passively_removable`.

The text "every 150 days" in `GER_disabled_black_monday_tt` and `GER_black_monday_game_over_draw_tt` is overridden in `localisation/replace/zz_fork_black_monday_l_english.yml`.

Bulgaria's own Black Monday chain (`BUL_bnb_state_integration_tt`, every 180 days) is separate and unchanged.
