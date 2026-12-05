# 0021 — A two-year military government in Russia after the Treaty of Moscow

**Status:** accepted and implemented on branch `postwar-junta` (2026-12-05). Not tested in game.

## Context

When Germany defeats a Savinkov Russia, KR 1.7.2 first fires "The Death of Savinkov" (`russia_events.918`). It sets `RUS_savinkov_suicide` and puts the army in power through `RUS_military_restore_republic`:
- Wrangel, if he is army chief, with his regency (`russia_monarchist_events.80`) five days later;
- otherwise Markov, with KR's constituent-assembly event a day later.

The text of that death becomes a bomb plot in decision 0018.

The Treaty of Moscow then gives the rest of Russia to a new Russia (`RSA`). `RUS_setup_demrus_postwar` gives that country a post-war government chosen from Germany's government:
- constitutional monarchy (social conservative);
- social conservative;
- social liberal;
- market liberal;
- or Vonsyatsky's national populists.

The one exception is Boldyrev, when the Free Russian Army is allied to Germany. Characters such as Wrangel and Denikin stay behind in the old Russia.

The post-war political focus tree checks the government's ideology. Its party branches are bypassed only by a matching government, and many branches need a democratic one. A paternal-autocrat junta would leave most of it closed.

The user wanted a military government after the treaty that can still use the democratic focus tree. They chose to keep KR's ideology under a military leader, for two years, and not to apply it to Boldyrev's Russia (2026-12-05).

## Decision

- `fork_postwar_junta_apply` (`common/scripted_effects/zz_fork_postwar_junta_effects.txt`) is called at the end of `RUS_set_up_peace_conference_with_germany`, after the new Russia has its government. It applies only if both hold:
  - the old Russia has `RUS_savinkov_suicide`;
  - the new Russia's leader is not Boldyrev.
- When it applies:
  - It sets the global flag `fork_postwar_junta`.
  - The coup leader heads the government: Wrangel if he leads the old Russia, moved to the new Russia; otherwise Markov, who KR already moves there.
  - He gets a country-leader role of the ruling party's ideology and is promoted to lead it. The ruling party stays the one KR chose.
  - Elections are switched off (`set_politics`, same ruling party).
  - The new Russia gets KR's "Republic Under Watch" (`RUS_republic_under_watch`) unless it already has it.
  - `fork_junta.1` ("The Generals Step Aside") is scheduled 730 days later.
- `fork_junta.1` runs `fork_postwar_junta_end`:
  - it removes the general's country-leader roles, so the party's own leader takes over again;
  - it allows elections.
  - "Republic Under Watch" stays; KR's focuses remove it.
- Wrangel's regency (`russia_monarchist_events.80`) gets a trigger: it does not fire once the flag is set. Otherwise it could fire on the new Russia after Wrangel moved there.

## Upstream edits

Each added line is marked `# fork 0021`:
- `common/scripted_effects/RUS effects (Russia).txt`: one call after `fork_tom_protect_far_east`;
- `events/RUS events (Russia).txt`: one trigger line in `russia_monarchist_events.80`.

## Assumptions to test in game

- A character can hold a second country-leader role of another ideology, and `promote_leader` makes him the ruling party's leader.
- After `remove_all_country_leader_roles`, the ruling party's previous leader (KR's politician) becomes leader again.
