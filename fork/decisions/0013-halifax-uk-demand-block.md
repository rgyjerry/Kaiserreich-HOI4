# 0013 — The United Kingdom cannot demand Scotland or Wales after the Halifax partition

**Status:** accepted and implemented on branch `halifax-uk-demand-block` (2026-12-03). Not tested in game.

## Context

Decision 0006 lets Germany demand, at the Halifax Conference, that Scotland (`SCO`) and Wales (`WLS`) become independent. It also forbids AI wars by the original `IMP` and `NFA` tags against them while `fork_halifax_partition_in_force` is set, but that ban covers only the AI's own war declarations, not KR's decisions and events (0006, "Known limits").

KR 1.7.2 has a targeted decision for the restored United Kingdom, `GBR_demand_uk_state` ("Demand [From.GetNameDef]", `common/decisions/GBR decisions (United Kingdom).txt`), with targets `SCO`, `WLS` and `NIR`. It costs nothing and is `fire_only_once`. The AI weight is 100 × 0.2 against Scotland or Wales, × 10 when the target is an ally or in no faction, and 0 while the United Kingdom is at war. The target answers in `united_kingdom_events.132` ("The British Demand"):
- "Very well..." (AI base 40): the United Kingdom annexes it (`.133`);
- "Absolutely not!" (AI base 60, halved when the target's alliance strength ratio is below 1): the United Kingdom declares war (`.134`).

Found in play: after the partition, the AI United Kingdom took the decision against both countries; Scotland agreed and was annexed, and Wales refused and was attacked.

A search of KR's focuses, decisions, events and effects found no other way for the United Kingdom to take Scottish or Welsh states without a war; the other transfers to `GBR` are colonial.

The user chose to block the decision only in games where the Halifax partition released the country, so KR's own reunification stays unchanged elsewhere.

## Decision

- New scripted trigger `fork_halifax_blocks_uk_demand` (country scope, `common/scripted_triggers/zz_fork_halifax_uk_triggers.txt`): true for `SCO` when the global flag `fork_halifax_released_SCO` or `fork_halifax_partition_in_force` is set, and for `WLS` when `fork_halifax_released_WLS` or `fork_halifax_partition_in_force` is set.
- `GBR_demand_uk_state` is hidden for such a target: one line `NOT = { FROM = { fork_halifax_blocks_uk_demand = yes } }` in both `visible` and `target_trigger`. `NIR` is unaffected.
- `fork_halifax_partition_britain` (0006) now also sets the permanent flag `fork_halifax_released_SCO` or `fork_halifax_released_WLS` when it transfers Scottish or Welsh states. Unlike `fork_halifax_partition_in_force`, nothing clears these flags.
- Campaigns whose partition ran before this change have only `fork_halifax_partition_in_force`. `common/on_actions/zz_fork_halifax_uk_on_actions.txt` (`on_weekly_SCO`, `on_weekly_WLS`) turns it into the permanent flag. Until that first weekly check, the trigger accepts `fork_halifax_partition_in_force` directly.

## Addition: no British AI war against them (2026-12-03)

The user then asked whether KR's events or focuses would still let Britain declare war on a Halifax-released Scotland or Wales. Every `declare_war_on`, `create_wargoal`, claim and annexation effect near a Scottish, Welsh or Great Britain reference was read:

- `united_kingdom_events.134` ("War it is") is reached only from `GBR_demand_uk_state`, now hidden for them.
- `GBR_demand_england` and its war chain (`united_kingdom_events.135`, `.137`) exclude targets whose original tag is `SCO` or `WLS`.
- The Union of Britain annexes Scotland and Wales only as its own subjects (`union_of_britain_events.360`).
- The Entente's demand for British land (`entente_events.340`) applies only to British subjects of Entente allies, or to British states that are not the owner's core; the partition makes neither.
- No British focus declares war on them or claims their states.

The remaining risk was an ordinary AI war. 0006's ban covers only `IMP` and `NFA`, and it ends when `fork_halifax_partition_in_force` is cleared: Germany's betrayal in a hand-back event, Germany's capitulation (`entente_events.330`), or a war between Germany and the Entente (`entente_events.332`).

`common/ai_strategy/zz_fork_halifax_uk.txt` adds `declare_war` −10000 against `SCO` while `fork_halifax_released_SCO` is set, and against `WLS` while `fork_halifax_released_WLS` is set, for AI countries whose original tag is `IMP` (the restored United Kingdom; KR's `GBR` alias is `original_tag = IMP` with `IMP_is_britain`), `ENG` (the Union of Britain) or `GBP` (Great Britain). The user chose all British tags rather than every AI country. 0006's ban, including its protection of Germany, is unchanged.

## Upstream edit

`common/decisions/GBR decisions (United Kingdom).txt`: two lines in `GBR_demand_uk_state`, each marked `# fork 0013`. Overriding the decision would mean defining it again under the same key in another file, and the engine's handling of a duplicate decision key is not documented.

## Known limits

- The AI strategy only removes the AI's wish to declare war; it does not stop players or war declarations written into events and decisions (none was found for Britain). Non-British countries are not covered: for example Ireland's decision "Reclaim Gaelic Lands" claims the Scottish Highlands and declares war on their owner, and Norway's focuses claim Orkney & Shetland.
- A decision already taken, or a demand event already pending, is not undone.
- In a campaign upgraded through the weekly check, `fork_halifax_partition_in_force` is also set when only French land was handed over. If Scotland or Wales then exists through another path, the United Kingdom cannot demand it either. New partitions set the per-country flags directly and avoid this.
- Not tested in game.
