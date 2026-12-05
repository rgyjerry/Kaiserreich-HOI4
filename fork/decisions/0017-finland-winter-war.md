# 0017 — A Finland outside every faction always fights Russia before the Second Weltkrieg, and always cedes land for peace

**Status:** accepted and implemented on branch `finland-winter-war` (2026-12-05). Not tested in game.

## Context

In KR 1.7.2 a Russo-Finnish war before the Second Weltkrieg needs this whole chain (`events/RUS events (Russia).txt`, `common/decisions/RUS decisions (Russia).txt`, `common/national_focus/RUS focus (Russia).txt`):

1. Russia completes the focus "Petrograd Security". Its AI weight is 5, or 25 when a Baltic country or Finland is in no faction. Some Russian paths never reach it before the war.
2. That focus activates the decision "Pressure Finland". The decision needs world tension above 35%, and "The Pre-Emptive War" or "The War to End All Wars" if Finland is in Germany's faction, guaranteed by Germany or allied to the Nordic Council. The AI does not take it when:
   - Russia is vulnerable or preparing for war;
   - Finland, its faction or its overlord is stronger;
   - the two governments are friendly.
3. "Demands to Finland" (`russia_foreign_policy_events.30`): Russia asks for a friendship treaty (AI weight 20) or for Karelia (weight 10).
4. Finland answers in `.31`. It can:
   - refuse;
   - appeal to Berlin (`.34`). The German player can then mediate, and Russia may accept the compromise (`.36`, `.37`);
   - accept. That gives a treaty or Karelia without war.
5. "Finland Refuses Demands" (`.39`): Russia declares war unless Finland is in a faction or Russia is at war with a major. The event starts the 180-day missions "Crush the Finns" (Russia) and "Survive" (Finland). If Russia has not taken Helsinki by then, "Stalemate in the Russo-Finnish War" (`.50`) and `.49` make Russia give Finland Karelia and more.
6. "The Russians are Winning" (`.40`, fire once): Finland above 30% surrender progress (40% if Russia is above 20%), and Viipuri lost. The AI asks for peace only while Germany exists. Both sides must be valid peace targets, so a Finland that joins a faction as a non-leader is no longer one. Russia's answer (`.41`) has been "accept" since decision 0010; `.42` cedes Russian cores and claims plus Viipuri.

The user wanted the following:
- if Finland is out of Germany's faction before the Second Weltkrieg, the war always happens;
- Finland then makes peace by ceding land, instead of fighting to capitulation and becoming a Russian puppet.

The user chose the recommended options and set the earliest date to 1 January 1938 (2026-12-05).

## Decision

### The war always starts

`fork_finwar.1` is a hidden event, checked for Russia. It fires once, when all of these hold:
- Russia is AI and not a subject;
- the date is 1 January 1938 or later, and the Second Weltkrieg has not begun;
- Russia is not at war with a major and can declare war on Finland;
- Russia and Finland have no non-aggression pact;
- Finland exists, is not a subject, is in no faction, owns Viipuri, and is not guaranteed by Germany.

It then does what option b of `.30` does: it demands Karelia (`RUS_demanded_karelia`) and sends Finland `.31` 14 days later. It also sets `fork_finwar_forced` on Finland. KR's own chain is unchanged and can still start the crisis earlier.

### Finland always refuses

In `.31`, when `fork_finwar_forced` is set:
- "Trust Russia? Never!" gets +100, added after KR's modifiers;
- "Appeal to Berlin for help" and "accept" get factor 0.

So an AI Finland refuses, and Russia declares war in `.39`, as in KR. A human Finland still chooses.

### During the war

`fork_finwar.2` is a hidden event that fires once, as soon as Russia is at war with Finland and has "Crush the Finns" active. This covers any war started by `.39`, including KR's own chain. It:
- removes "Crush the Finns" and "Survive", so there is no 180-day stalemate;
- forbids Finland to join or create a faction (`set_rule`), so it stays a valid peace target;
- if Finland is AI, sends Finland `fork_finwar.4` 365 days later.

### Peace

- In `.40`, the AI always asks for peace (`base = 100`, "Never!" `base = 0`), whether or not Germany exists.
- Safety net: if an AI Finland is still at war a year after the war started, `fork_finwar.4` sends Russia `.41`, just as `.40` would. This covers a Russian AI that never pushes far enough for `.40`.
- `.42` gets an explicit `RUS = { white_peace_with_ROOT = yes }`. KR's `.42` shows that peace only as a tooltip, and in its effects makes peace only with Russia's and the Internationale's allies. If Russia counts as its own ally, the added line does nothing.
- `fork_finwar.3` lifts the faction ban (`clear_rule`) once Finland is no longer at war with Russia.

## Upstream edits

`events/RUS events (Russia).txt`. Each changed line is marked `# fork 0017`:
- `.31`: the three `ai_chance` blocks (one added modifier each);
- `.40`: both `ai_chance` blocks, each now one line;
- `.42`: one added line.

HOI4 cannot override a single event from another file.

## Notes

- "Outside Germany's faction" is implemented as "in no faction". A Finland that was never in the Reichspakt, or that left it through the socialist revolution, also counts. KR's own decision excludes a socialist Finland; this fork event does not.
- Event-scripted `add_to_faction` calls may ignore `set_rule`. This is untested.
- `set_rule` and `clear_rule` follow KR's own use for China (`common/scripted_effects/01_China effects.txt`, `common/on_actions/on_actions_China.txt`).
