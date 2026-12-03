# 0012 — "Break Open the Gibraltar Straits" no longer cancels itself

**Status:** accepted and implemented on branch `gibraltar-cancel-fix` (2026-12-03). Not tested in game.

## Context

Germany's targeted decision `GER_break_open_gibraltar` ("Break Open the Gibraltar Straits", `common/decisions/GER decisions (Germany).txt`) is activated by a focus with `target = ROOT`. It costs 15 political power, runs for 20 days, and on removal adds a claim on Gibraltar (state 118) and declares war on its owner (`annex_everything`).

In KR 1.7.2 its `available` block requires the owner of state 118 to be:
- socialist or a dictatorship, when Germany has an elected government;
- socialist, otherwise.

Its `cancel_trigger` repeats the same check without negating it. The decision is therefore cancelled within hours of being taken in every case where it can be taken, and the war never comes. The political power is spent each time. Found in play: `game.log` shows "Decision complete GER_break_open_gibraltar" followed a few hours later by "Decision cancel GER_break_open_gibraltar", each time the decision is taken.

The government triggers involved (`common/scripted_triggers/_government_scripted_triggers.txt`): `has_elected_government` covers `social_democrat` and the other elected ideologies; `has_dictatorship_government` covers `paternal_autocrat` and `national_populist`.

## Decision

In the `cancel_trigger`, the government check now fires only when the target no longer fits the `available` condition:
- elected Germany: cancel when the owner of 118 is neither socialist nor a dictatorship;
- otherwise: cancel when the owner of 118 is not socialist.

The other cancel conditions (no longer able to declare war, not faction leader, the second Weltkrieg can no longer start, civil war or capitulation of the owner, a non-aggression pact or guarantee) are unchanged, as are `available`, the cost, the 20 days and the effects.

The negation is written as two `AND` blocks with `has_elected_government = yes` / `no`, not as `NOT` around KR's `if`/`else`: KR never wraps an `if` trigger in `NOT`, while `has_elected_government = no` and `has_dictatorship_government = no` are used elsewhere in KR.

## Upstream edit

`common/decisions/GER decisions (Germany).txt`: in `GER_break_open_gibraltar`'s `cancel_trigger`, the 12-line `if`/`else` block is replaced by 11 lines, each marked `# fork 0012`. Overriding the decision would mean defining it again under the same key in another file, and the engine's handling of a duplicate decision key is not documented, so the upstream file is edited.

## Known limits

- The decision state is read live, so the fix applies to running campaigns after a restart of the game; saves need no change.
- Not tested in game.
