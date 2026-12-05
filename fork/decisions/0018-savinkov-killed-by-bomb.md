# 0018 — Savinkov is killed by an army bomb plot

**Status:** accepted and implemented on branch `savinkov-bomb` (2026-12-05). Text only; not checked in game.

## Context

When Germany defeats a Savinkov Russia, KR 1.7.2 fires "The Death of Savinkov" (`russia_events.918`, `events/RUS events (Russia).txt`) before Germany's Treaty of Moscow event (`russia_foreign_policy_events.1300`). It can be reached three ways:
- through Russia's popular anger (`.920`);
- through the scripted peace check (`russia_foreign_policy_events.1299`);
- through the Boldyrev unification event.

The event sets `RUS_savinkov_suicide` and calls `RUS_military_restore_republic`. That effect makes the army chief, Markov or Denikin the paternal-autocrat leader, with elections off.

The texts gave two causes of death:
- the event: heart failure after a morphine overdose, with an unfired revolver at his side;
- the news event "Death of Savinkov" (`russia_news_events.4`, sent by `RUS_remove_savinkov` when the flag is set): suicide in his bunker.

The user wanted him killed by a bomb in an army coup, followed by a military government (2026-12-05, option A).

## Decision

`localisation/replace/zz_fork_savinkov_l_english.yml` overrides:
- `russia_events.918.d`: a staff colonel's briefcase bomb at a War Cabinet meeting kills Savinkov. Army units hold the headquarters, the plotters arrest the surviving Svobodnik leaders, and [GetArmyChief] announces that the army has taken power;
- `russia_news_events.4.d`: Savinkov was killed by an officers' bomb, and the army seized the capital and set up a military government.

The title, the option text and the scripts are unchanged. The flag keeps its KR name `RUS_savinkov_suicide`.

## Not changed here

What government Russia gets after the Treaty of Moscow is decided by `RUS_setup_demrus_postwar`, according to Germany's government; it is democratic in most cases. The user asked for a second read-only investigation of the post-war focus tree before deciding whether to replace it with a military government.
