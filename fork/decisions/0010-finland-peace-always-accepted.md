# 0010 — AI Russia always accepts Finland's peace offer

**Status:** accepted and implemented on branch `finland-peace` (2026-11-30). Not tested in game.

## Context

In KR 1.7.2 a separate Russo-Finnish war can end with Finland ceding land and staying independent (`events/RUS events (Russia).txt`):

- `russia_foreign_policy_events.40` ("The Russians are Winning") fires once for Finland under these conditions:
  - Finland and Russia are valid peace targets, so neither is in a faction as a non-leader or is a subject;
  - Finland is above 30% surrender progress and has lost Viipuri (146);
  - Finland is above 40% if Russia is above 20%.

  AI Finland asks for peace only while Germany exists.
- `.41` ("Finland Sues for Peace") goes to Russia. "Accept their surrender" leads to `.42`: Finland cedes every state that is a Russian core or claim, plus Viipuri, makes a white peace, and stays independent with a one-year truce.
- AI weights before this change:
  - accept: 10, but 0 when Finland is AI and Germany does not exist;
  - refuse: 0, plus 10 under Savinkov and 10 if Russia is expansionist, and 0 when Finland is a player.
  - So against an AI Finland, Russia accepted only about a third of the time under an expansionist Savinkov government, and never once Germany was gone.
- Refusing leads to `.43`. There Finland can call on Germany (`.44`): if Germany intervenes (`.46`, `.47`), Finland cedes only Viipuri.

The user wanted Russia to accept every time.

## Decision

In `.41`, the AI weight of "Accept their surrender" is `base = 100` with no modifiers, and of "Refuse" `base = 0`. A human player in Russia still chooses. Finland's own choice in `.40` and Germany's mediation are unchanged.

## Upstream edit

`events/RUS events (Russia).txt`: the two `ai_chance` blocks of `russia_foreign_policy_events.41`, each now one line marked `# fork 0010`. HOI4 cannot override a single event from another file.
