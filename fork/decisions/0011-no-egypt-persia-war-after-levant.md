# 0011 — No Egyptian–Persian war after the Ottoman surrender

**Status:** accepted and implemented on branch `persia-egypt-no-war` (2026-11-30). Not tested in game.

## Context

When the Ottoman Empire surrenders in the Levant Crisis, Egypt's "Treaty of Antalya" (`levant_crisis_events.2`, `events/04 Levant Crisis Post-War events.txt`) gives Persia Van, Sulaymaniyah and the Iraqi states it claims, if Persia was at war with the Ottomans. The same event then sends Egypt `levant_crisis_events.16`, "Persia Annexes Iraq". That event fires only if Persia owns Baghdad (291) and Egypt leads a faction, and it starts this chain:

- Egypt demands that Persia leave Iraq (AI always).
- Persia refuses (AI 75%, less when weaker or with non-default Iraq rules).
- Egypt declares war (AI always, unless Persia is in a faction led by a major).
- Peace comes through the Treaty of Aleppo (`.20`–`.23`).

The user wanted no Egyptian–Persian war after the treaty.

## Decision

`levant_crisis_events.16` gets `always = no` as the first line of its trigger. Event 2 is its only caller, so the demand, the refusal and the war never happen, for players or AI. Persia keeps whatever Iraqi states the treaty gave it.

Not changed:
- Egypt's later focus "Liberate Arabistan" (`EGY_Liberate_Arabistan`), which can still declare war on Persia when Egypt and Iraq share a faction;
- the Ottoman–Persian Gulf decisions.

## Upstream edit

`events/04 Levant Crisis Post-War events.txt`: one added line, marked `# fork 0011`. HOI4 cannot override a single event from another file.
