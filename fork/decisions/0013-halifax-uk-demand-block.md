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

## Upstream edit

`common/decisions/GBR decisions (United Kingdom).txt`: two lines in `GBR_demand_uk_state`, each marked `# fork 0013`. Overriding the decision would mean defining it again under the same key in another file, and the engine's handling of a duplicate decision key is not documented.

## Known limits

- Wars are not blocked: KR events that declare war, and AI war declarations once 0006's ban has lapsed, still apply.
- A decision already taken, or a demand event already pending, is not undone.
- In a campaign upgraded through the weekly check, `fork_halifax_partition_in_force` is also set when only French land was handed over. If Scotland or Wales then exists through another path, the United Kingdom cannot demand it either. New partitions set the per-country flags directly and avoid this.
- Not tested in game.
