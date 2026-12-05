# 0019 — Brest and Polesia start as part of Belarus

**Status:** accepted and implemented on branch `ukraine-hook-belarus` (2026-12-05). Not tested in game.

## Context

At the 1936 start, Ukraine's westernmost land forms a hook running north-west from Volhynia, between Poland (Lublin, Chelm), Lithuania (Bialystok, Volkovysk) and Belarus (Pinsk). It is made of two states:

| State | Victory points | Infrastructure | Manpower |
|---|---|---|---|
| Brest (93) | 5 | 4 | 246,239 |
| Polesia (997) | 1 | 2 | 247,012 |

The user asked what giving the hook to Belarus and Poland would affect. I first proposed Brest to Poland and Polesia to Belarus. The user chose the alternative: both states go to Belarus, Belarus gets cores, and Ukraine keeps its cores (2026-12-05).

The map is outside the repository: `Ukraine_hook_split_map.png` in the Hearts of Iron IV folder.

## What refers to the two states (checked before the change)

**Needs a fix when Ukraine does not own them:**
- Ukraine's peasant revolt (VDR):
  - "Rebels in Brest and Polesia" (`ukraine_revolt_events.4`) leads to "Brest Saved" or "Brest Fallen" (`.5`, `.6`);
  - the decision "Secure Brest" (`UKR_secure_brest`);
  - all of these make Brest and Polesia demilitarised zones.
- The railway decision "Great Western Railway" (`UKR_great_western`) needs full control of Brest and runs its line to Brest. It counts towards `UKR_industrial_reforms_complete`, so a lost Brest would block it for good.
- The land reform event `ukraine_land_reform_events.5`, option b, raises Polesia's state category.

**Works with any owner:**
- Poland's "To Brest and Beyond" railway and its other Brest checks;
- Belarus's "Reclaim Homiel" claims on Brest and Polesia;
- the annexation triggers and events;
- the integration-compliance lists in the Russian, Polish and Belarusian history and effects, which already list both states;
- Poland's claim on Brest when Ukraine revolts against the Reichspakt;
- Ukraine's AI building target on Brest.

No unit, air wing or ship starts in either state.

## Decision

- `history/states/93 - Brest.txt` and `history/states/997 - Polesia.txt`: `owner = BLR`, plus `add_core_of = BLR`. Ukraine's core stays. A state cannot be given its history from a second file, so both files are edited in place.
- `ukraine_revolt_events.4` fires only if Ukraine owns Brest or Polesia.
- `.5` and `.6` make each state a demilitarised zone only if Ukraine owns it.
- "Secure Brest" targets Brest only if Ukraine owns it, and makes Polesia a demilitarised zone only if Ukraine owns it.
- "Great Western Railway" needs control of Brest only if Ukraine owns it. Without Brest, the level-2 line runs from Kyiv to the western end of Volhynia (province 11441) instead of to Brest.
- The Polesia option of the land reform event raises the state category only if Ukraine owns Polesia.

Effects on strength: Ukraine loses about 0.49 million manpower and 6 victory points at the start, and Belarus gains them.

## Upstream edits

Every added line is marked `# fork 0019`:
- `history/states/93 - Brest.txt`
- `history/states/997 - Polesia.txt`
- `common/decisions/UKR decisions (Ukraine).txt`
- `events/UKR events (Ukraine).txt`

The change needs a new game.
