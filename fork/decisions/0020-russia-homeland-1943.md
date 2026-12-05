# 0020 — AI Russia gets "Defence of the Motherland" when invaded from 1943

**Status:** accepted and implemented on branch `russia-homeland-1943` (2026-12-05). Not tested in game.

## Context

The user wanted Russia to get an extra buff in the Second Weltkrieg if its homeland is invaded. Two conditions:
- it may only start from 1943;
- an attack coming from the Finnish side does not count.

KR 1.7.2 already has "Great Patriotic War" (`common/ideas/RUS ideas (Russia).txt`):
- `RUS_patriotic_war_2`, for the Ukrainian hard mode;
- `RUS_patriotic_war_3`, AI only, when Germany refuses Russia's peace offer.

The user chose the following (2026-12-05):
- the north-west is excluded by region;
- a Russia still occupied on 1 January 1943 gets the buff that day;
- the stronger modifiers, those of `RUS_patriotic_war_3`;
- the buff lasts until peace;
- it applies to an AI Russia, against any enemy.

## Decision

- New national spirit "Defence of the Motherland" (`fork_rus_homeland_defence`, `common/ideas/zz_fork_russia_homeland_ideas.txt`). Its modifiers are those of `RUS_patriotic_war_3`:

  | Modifier | Value |
  |---|---|
  | war support | +25% |
  | stability in war | +25% |
  | army morale | +10% |
  | conscription | +1% |
  | attack and defence on cores | +15% each |
  | factory output | +20% |

- `common/on_actions/zz_fork_russia_homeland_on_actions.txt` checks every week (`on_weekly_RUS`). Russia gets the spirit when all of these hold:
  - Russia is AI;
  - the date is 1943 or later;
  - the Second Weltkrieg has begun and Russia is at war;
  - an enemy controls one of Russia's own states other than Murmansk (213), Petsamo (722), White Karelia (215), Olonets (216) and Karelia (146). Who holds those five makes no difference.
- The spirit is removed once Russia is at peace. A later war can give it again.
- It stacks with KR's "Great Patriotic War" and with the "Stronger Russia" rule (decision 0014).
- No KR file is changed.
