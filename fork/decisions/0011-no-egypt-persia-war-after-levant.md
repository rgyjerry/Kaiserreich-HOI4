# 0011 — AI Persia gives Iraq up after the Ottoman surrender

**Status:** accepted and implemented on branch `persia-egypt-no-war` (2026-11-30). Not tested in game.

## Context

When the Ottoman Empire surrenders in the Levant Crisis, Egypt's "Treaty of Antalya" (`levant_crisis_events.2`, `events/04 Levant Crisis Post-War events.txt`) gives Persia Van, Sulaymaniyah and the Iraqi states it claims, if Persia was at war with the Ottomans. The same event then sends Egypt `levant_crisis_events.16`, "Persia Annexes Iraq". That event fires only if Persia owns Baghdad (291) and Egypt leads a faction, and it starts this chain:

- Egypt demands that Persia leave Iraq (`.16.a`, AI always).
- Persia answers in `.17`, "Egypt Demands the Liberation of Iraq":
  - "If they want Iraq, they can fight for it" (`.17.a`): AI 75, or 0 if Persia is weaker or the Iraq game rules are not default. It leads to `.18`, where Egypt declares war (AI always, unless Persia is in a faction led by a major), and peace through the Treaty of Aleppo (`.20`–`.23`).
  - "We cannot fight them" (`.17.b`): AI 25. Persia drops its claims on Iraqi cores and releases Iraq. Egypt gets `.19` ("Persia Withdraws from Iraq") and then `.7` ("The Iraqi Declaration of Independence"). There is no war.

The user wanted no Egyptian–Persian war after the treaty, by having Persia accept the demand.

## Decision

In `.17`, the AI weight of "If they want Iraq, they can fight for it" is `base = 0`, and of "We cannot fight them" `base = 100`, both without modifiers. AI Persia therefore always withdraws and releases Iraq, and no war follows.

A first version on this branch disabled `.16` entirely. The user preferred Persia's withdrawal, so that version was removed.

Still possible:
- a player Persia can refuse, and a player Egypt can decline to make the demand (`.16.b`);
- Egypt's later focus "Liberate Arabistan" (`EGY_Liberate_Arabistan`), when Egypt and Iraq share a faction;
- the Ottoman–Persian Gulf decisions.

## Upstream edit

`events/04 Levant Crisis Post-War events.txt`: the two `ai_chance` blocks of `levant_crisis_events.17`, each now one line marked `# fork 0011`. HOI4 cannot override a single event from another file.
