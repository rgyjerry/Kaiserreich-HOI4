# Worklog

One entry per session, newest first.

## 2026-12-15 — Treaty of Moscow settlement

- Branch `treaty-settlement-0030`, commit `66e64344` (decision 0030). Keep the military transition republican, protect Amur-Ussuri from the rival government and annexation routes, and handle the Finnish succession in Saint Petersburg.
- Both fork audits reported zero problems in the overrides. Static checks covered script nesting, the two treaty setup paths, five FER focuses, three events, the weekly cleanup, both coronations and the succession event. In-game checks remain open in the backlog.

## 2026-12-15 — Fengtian footholds in a multi-sided war

- Branch `fengtian-province-peace`, commit `0fa36328` (decision 0029). Use province control to detect a partial German-side occupation even when other countries fight separately.
- Checked all 184 provinces in the 11 opening states against state history. Simulated mixed and independent advances and verified the existing request gates. The fork audit reported zero problems. In-game verification remains pending.

## 2026-12-15 — China campaign AI in all years

- Branch `china-front-all-years`, commit `d00b8ca9` (decision 0028). Removed the 1945 cutoff from the campaign AI and kept the separate diplomatic settlement timer.
- The fork audit reported zero problems. Trigger simulations covered three existing saves, objectives and defence across the former cutoff, a persistent hold, peace and renewed war. In-game behaviour remains unverified.

## 2026-12-15 — Global China campaign AI

- Branch `global-china-campaign`, commit `0dea9a44` (decision 0027). Enabled the China AI phases independently of the optional settlement. Updated the leader and belligerent checks and removed overlapping reinforcement bonuses.
- Checked existing saves and simulated alternate leaders, sides, regional changes, peace, renewed mainland presence and the 1945 transition. The fork script audit reported zero problems. Actual in-game AI assignments remain unverified.

## 2026-12-15 — Mainland China before Japan

- Branch `mainland-before-japan`, commit `faa4b97f` (decision 0026). AI opponents of Japan prioritise the mainland until hostile control and troop presence there end.
- Verified all 102 state IDs against the map, simulated entry, expiry, re-entry, separate peace and coastal exceptions, and ran the fork audit with zero problems. In-game order allocation remains unverified.

## 2026-12-14 — Syrian status quo

- Branch `syria-accept-status-quo` from `china-front-defence`, commit `e22714aa` (decision 0025). Opt-in bilateral peace and the war support effect of the acceptance option.
- Fork script audit passed. Simulated immediate and delayed peace completion, repeat ticks and an unmarked control. In-game verification remains pending.

## 2026-12-14 — United Front defence

- Branch `china-front-defence` from `china-front-balance`, commit `2817d066` (decision 0024). Shared regional requests, separate offensive objectives and defensive orders, and friendly rear areas for returning Chinese troops.
- The fork audit reported zero problems. Simulated triggers covered inactive saves, northern and Yangtze control changes, fallback to the north, the defensive halt and expiry. In-game behaviour remains unverified.

## 2026-12-14 — Optional China front settlement

- Branch `china-front-balance`, commit `ba382371` (decision 0023). Added an opt-in settlement for Mongolia and Xinjiang, army withdrawals and time-limited Japanese and Fengtian AI priorities.
- Checked the marker gate, state lists, offensive phases, third-party control of Nanjing, hold conditions and expiry with simulated trigger inputs. The fork script audit reported zero problems. In-game validation remains pending.

## 2026-12-10 — Kaiserreich 1.7.2a for game version 1.20.2

- Read-only first: the game updated to 1.20.2.0 and upstream released 1.7.2a (one commit, `820044d7`). It sets `supported_version = "1.20.2.*"` and renames five doctrine and technology bonuses from `max_strength` to the new `max_strength_factor`. None of its 12 files is changed by the fork, so the merge had no conflicts. The new sprite `GFX_idea_ROM_figurehead_king_nicholas` has no texture in upstream and is not used yet.
- Branch `kr-1.7.2a` from `master`, merged `upstream/master` (`3e4ba73f`), and fast-forwarded `master` to it. Merged `master` into `fix-fengtian-peace-trigger`.
- Set `supported_version="1.20.2.*"` in the launcher file `../Kaiserreich-HOI4.mod`, outside the repository, so the launcher no longer reports a version mismatch.
- Checked the 2026-12-09 branch against the current files. The 11 states in the Fengtian list are exactly the states that `history/states` gives to `FNG`, and the `any_state_of` and flag `value` syntax matches the game documentation and existing KR scripts.
- `audit_country_names.py`: 0 override problems. `check_fork_cosmetics.py`: 441 cosmetic tags, 0 problems.
- At the user's request, fast-forwarded `master` to `fix-fengtian-peace-trigger` (which already held 1.7.2a) and pushed it. Not tested in game.

## 2026-12-09 — Fengtian opening territory and peace cooldowns

- Branch `fix-fengtian-peace-trigger` from `master`. Japan's offer checks the 11 states Fengtian owns on 1 January 1936. The mod no longer records or reads a later ownership snapshot.
- The Japanese offer and the two British offers set a positive 365-day cooldown. Each weekly trigger checks the value of its own flag. Updated the tooltip, decision 0006 and the backlog.
- Static checks verified the state list against opening ownership and passed for all three cooldowns. The name and script audits reported zero problems. The backlog records the remaining in-game checks.
- Commit `1592e311` implements the change.

## 2026-12-05 — The Finnish king in Saint Petersburg

- Read-only first: Finland's kings (Fredrik Kaarle I, then Väinö I from about May 1940), KR's `FIN_monarchy` cosmetic as the marker of the kingdom, and what happens to the kings when it falls.
- Branch `spb-finnish-king` from `master`. Once the Kingdom of Finland is gone (at the treaty or later, checked weekly), the living Finnish king leads the Free City of Saint Petersburg as authoritarian democrat, elections kept; otherwise Dolgorukov stays. Options chosen by the user (all as recommended). Fork files only. Decision record 0022; in-game test added to the backlog. `check_fork_cosmetics.py`: `promote_character = <ideology>` no longer read as a character; 0 problems.
- Commits: `4de60f50` (the change), and the commit that adds this entry.
- At the user's request, fast-forwarded `master` to `spb-finnish-king` and pushed it.

## 2026-12-05 — Military government after the Treaty of Moscow

- Branch `postwar-junta` from `master`. When Savinkov died in the army coup, the new Russia (`RSA`) keeps the ruling party KR chooses after the Treaty of Moscow, so its focus tree works as in KR, but the coup general (Wrangel or Markov) leads it, elections are off and it gets "Republic Under Watch"; two years later "The Generals Step Aside" restores the party's leader and elections. Not applied to Boldyrev's Russia. Wrangel's regency cannot fire after the treaty. Design (option A, two years) chosen by the user. Upstream edits marked `# fork 0021`. Decision record 0021; in-game test added to the backlog. `check_fork_cosmetics.py`: `elections_allowed` added; 0 problems. Commit `8904c095`. Not tested in game.
- At the user's request, merged `savinkov-bomb`, `ukraine-hook-belarus`, `russia-homeland-1943` and `postwar-junta` into `master` (the worklog, backlog, `AGENTS.md` and `check_fork_cosmetics.py` conflicts resolved by keeping both sides) and pushed it.

## 2026-12-05 — "Defence of the Motherland" for AI Russia

- Branch `russia-homeland-1943` from `master`. From 1 January 1943, an AI Russia at war in the Second Weltkrieg gets "Defence of the Motherland" (the modifiers of KR's second "Great Patriotic War") while an enemy holds any of its states outside Murmansk, Petsamo, White Karelia, Olonets and Karelia; it lasts until peace. Options chosen by the user. New fork idea, on_action and localisation files; no KR file changed. Decision record 0020; in-game test added to the backlog. `check_fork_cosmetics.py`: `always` and `has_war` added; 0 problems. Commit `27cfbb8f`. Not tested in game.
- Also corrected decision 0019 on `ukraine-hook-belarus`: Brest goes to Poland, Polesia to Belarus (commit `fdecddb2`).
- Read-only: whether a post-war military government could use the democratic focus tree; options put to the user.

## 2026-12-05 — Savinkov's death, Brest and Polesia, post-war Russian government

- Read-only first: "The Death of Savinkov" always precedes the Treaty of Moscow; the military takes power there, but the treaty's new Russia (`RSA`) gets a democratic government chosen from Germany's government (`RUS_setup_demrus_postwar`). Ukraine's western "hook" is Brest (93) and Polesia (997); listed what refers to them and drew a map (outside the repository).
- Branch `savinkov-bomb` from `master`: Savinkov is killed by an army bomb plot instead of a morphine overdose or suicide (two localisation overrides). Decision record 0018. Commit `9ab299ea`.
- Branch `ukraine-hook-belarus` from `master`: Brest and Polesia start in Belarus with Belarusian cores (first version), Ukraine keeps its cores; Ukraine's revolt events, "Secure Brest", "Great Western Railway" and a land reform option check ownership. Choices by the user. Upstream edits marked `# fork 0019`. Decision record 0019; in-game test added to the backlog. Commit `bac8255b`. Not tested in game.
- Second read-only investigation (user's choice): the post-war Russian focus tree is built for elected parties; under a permanent paternal-autocrat junta most party branches stay closed. Options put to the user; nothing changed.
- `check_fork_cosmetics.py` reports 0 problems.

## 2026-12-05 — Russo-Finnish war before the Second Weltkrieg

- Read-only first: traced KR's chain from "Petrograd Security" and "Pressure Finland" through Finland's answer, the declaration, the 180-day missions and "The Russians are Winning"; found six points where the war may not happen, the 180-day stalemate that hands Karelia to Finland, and that KR's `.42` makes peace with Russia only in its tooltip.
- Branch `finland-winter-war` from `master`. From 1 January 1938 (date chosen by the user), an AI Russia demands Karelia from a Finland in no faction and not guaranteed by Germany; Finland always refuses without appealing to Berlin; during the war there is no 180-day timer and Finland cannot join or create a faction; AI Finland always asks for peace, with a one-year safety net; Russia explicitly makes peace in `.42`. Options chosen by the user (all as recommended). Upstream edits in `events/RUS events (Russia).txt`, marked `# fork 0017`. Decision record 0017; in-game test added to the backlog. Not tested in game.
- `check_fork_cosmetics.py` reports 0 problems.
- Commits: `508170f0` (the change), and the commit that adds this entry.
- At the user's request, fast-forwarded `master` to `finland-winter-war` and pushed it.

## 2026-12-04 — Choose Germany's political route by event

- Read-only first: three sub-agents (Opus, medium) traced the Schleicher, Schwarz-Weiß-Rot and Demokratische Union/Goerdeler routes; the main session read the shared election start and checked their findings against the files.
- Branch `german-politics-skip` from `master`. New game rule "German Politics: Choose Route by Event" (default off): in January 1936 a human Germany picks a route instead of the election campaign, and the route's political mini-games are settled automatically (Reichstag game, Ruhrkampf, Hugenberg crisis, DU coalition game and Prussian crisis, Bavarian crisis); the S-W-R capstone path is completed when "Die Konservative Revolution" opens. Design choices by the user (hybrid, January, Goerdeler at once, DU as one option, review before commit). Upstream hooks in three German files, marked `# fork 0016`. Decision record 0016; in-game test added to the backlog. Not tested in game.
- An adversarial review (sub-agent, Opus, high) found no script errors; fixed from it: route start moved from day 15 to day 28 after the election set-up (Prussia events race), the Prussian crisis win from 7 to 15 days, the January event text, and the record's Goerdeler and S-W-R notes. Open: the S-W-R capstone closes the Kleist line and the other wing as soon as the tree opens.
- `check_fork_cosmetics.py` reports 0 problems.
- Commits: `ec183e73` (the change), and the commit that adds this entry.
- At the user's choice, the S-W-R focus completion became a decision, "Settle the Coalition's Course", so the Kleist line and the other wing stay open until the player takes it. `check_fork_cosmetics.py` checks the new decision file like every `common/*/zz_fork_*` file; `fire_only_once` added to its built-ins, and it reports 0 problems. Commit: the one that updates this entry.
- At the user's request, fast-forwarded `master` to `german-politics-skip` and pushed it.

## 2026-12-04 — Japan leaves the Co-Prosperity Sphere when it makes peace

- Read-only first: confirmed from the fork's scripts what Japan's peace with Germany (decision 0006) does; Fengtian stayed in the Co-Prosperity Sphere.
- Branch `japan-leaves-sphere` from `master`. On acceptance Japan now frees its subjects, dissolves the Co-Prosperity Sphere and, with its freed subjects, makes a white peace with every enemy (Germany's acceptance) or with the Entente's side (the Entente's acceptance); other former members keep their wars. The colonies cession and the 10-year protection stay. Event texts and tooltips rewritten. Choices by the user; recorded as a revision in decision 0006, backlog test 3 updated. Not tested in game.
- `check_fork_cosmetics.py` reports 0 problems.
- Commits: `8ffd8f02` (the change), and the commit that adds this entry.
- Then, at the user's request, the Entente is offered peace only after Germany accepts; Germany's peace leaves the war with the Entente running until the Entente decides, and a German refusal means no Entente offer. Commit `1d85e342` and the commit that updates this entry.
- At the user's request, fast-forwarded `master` to `japan-leaves-sphere` and pushed it.

## 2026-12-04 — Free City of Saint Petersburg

- Read-only first: KR has no Petrograd country; its free-city precedents are "Free City of Riga" and the "Free State of East Prussia".
- Branch `treaty-free-city` from `master`. New country tag `SPB`, the fork's first (tag, country and history files, a scripted flag, party names from Russia's). The Treaty of Moscow now also releases Petrograd as the "Free City of Saint Petersburg", guaranteed by Germany, protected from Russia like the Amur-Ussuri Republic, and led by Pyotr Dolgorukov, moved from Russia. Design approved by the user; leader chosen at the user's request for a Russian character. Recorded as an addition to decision 0015; `AGENTS.md` lists the new file locations. Not tested in game.
- `check_fork_cosmetics.py`: `promote_leader` added; it reports 0 problems.
- Commits: `699ca952` (the change), and the commit that adds this entry.
- At the user's request, fast-forwarded `master` to `treaty-free-city`, and pushed it.

## 2026-12-04 — Treaty of Moscow terms

- Read-only first: worked out which Russian states the Treaty of Moscow sends to the peace conference and drew maps for the user (outside the repository). Found that `RSA`'s states in the Baltic, Belarusian, Lithuanian and Ukrainian ambition areas always return to the conference, and that Central Asia is released, not sent to the conference, unless Russia is at war there.
- Branch `treaty-of-moscow-terms` from `master`. New fork effects called from `RUS_set_up_peace_conference_with_germany`: the four Mountain Republic states and the five states north of them become the "Ciscaucasian Federation" (`MNR`, guaranteed by Germany); Russian-owned cores of Kazakhstan, Turkestan, Bukhara and Khiva go back to them; Primorye and Amur become the "Amur-Ussuri Republic" (`FER`), protected by a non-aggression pact, an AI war ban and closed KR events and focus. Ukraine's gain shrinks to Rostov. Names chosen by the user; German East Asia unchanged. Upstream edits in three files, marked `# fork 0015`. Decision record 0015; in-game test added to the backlog. Not tested in game.
- `check_fork_cosmetics.py`: two engine keywords added; it reports 0 problems.
- Commits: `98fd704f` (the change), and the commit that adds this entry.
- At the user's request, fast-forwarded `master` to `treaty-of-moscow-terms`, and pushed it.

## 2026-12-04 — Stronger Russia game rule

- Read-only first: KR's custom difficulty "Strengthen the Russian Republic" (`diff_strong_ai_generic`) adds no manpower, resources, factory output or aircraft, which is where an AI Russia had failed in play. Counted Russia's 1936 start from `history/states`: 104 states, none at infrastructure 5, 83 factories, about 233 free shared slots.
- Branch `stronger-russia-rule` from `master`. New game rule `fork_stronger_russia` (Strong / Very Strong), AI Russia only, applied once from `on_startup`: infrastructure 5 everywhere, +50/+50 or +90/+90 civilian/military factories (European states first), rubber and coal in four Ural states, a national spirit (`conscription_factor`, `industrial_capacity_factory`) and a fighter production factor for the AI. Values chosen by the user. No upstream edit. First fork file in `common/ideas/`; `AGENTS.md` updated. Decision record 0014; in-game test added to the backlog. Not tested in game.
- `check_fork_cosmetics.py`: three engine keywords added; it reports 0 problems.
- Commits: `b0ac69e9` (the change), and the commit that adds this entry.
- At the user's request, fast-forwarded `master` to `stronger-russia-rule` and pushed it with this entry.

## 2026-12-03 — No British AI war on Halifax-released Scotland or Wales

- Read-only first: every KR war, war goal, claim and annexation effect near Scottish, Welsh or Great Britain references was read. Britain's only war on them (`united_kingdom_events.134`) is reached through `GBR_demand_uk_state`, already hidden by 0013; the other chains exclude them or need them as subjects. The remaining risk is an ordinary AI war, and 0006's ban lapses when `fork_halifax_partition_in_force` is cleared.
- Branch `halifax-uk-war-ban` from `master`. New `common/ai_strategy/zz_fork_halifax_uk.txt`: `declare_war` -10000 against `SCO` / `WLS` for AI countries of original tag `IMP`, `ENG` or `GBP` (the user's choice), tied to the permanent flags `fork_halifax_released_SCO` / `_WLS`. No upstream edit. Decision record 0013 extended; in-game test added to the backlog. Not tested in game.
- Checks: braces balanced and CRLF; `check_fork_cosmetics.py` reports 0 problems.
- Commits: `be021ed3` (the change), and the commit that adds this entry.
- At the user's request, fast-forwarded `master` to `halifax-uk-war-ban` and pushed it with this entry.

## 2026-12-03 — The United Kingdom cannot demand Scotland or Wales after Halifax

- Read-only first: after a Halifax partition, KR's `GBR_demand_uk_state` let the AI United Kingdom absorb Scotland and attack Wales; 0006's AI war ban does not cover decisions. No other KR route moves Scottish or Welsh states to the United Kingdom without a war.
- Branch `halifax-uk-demand-block` from `master`. The user chose to block the decision only where the partition released the country. New trigger `fork_halifax_blocks_uk_demand`; two lines marked `# fork 0013` in the decision's `visible` and `target_trigger`; the partition effect sets permanent flags `fork_halifax_released_SCO` / `_WLS`; a weekly check upgrades campaigns partitioned before this change. Decision record: `fork/decisions/0013-halifax-uk-demand-block.md`; 0006 cross-referenced; in-game test added to the backlog. Not tested in game.
- Checks: braces balanced and CRLF in all four script files; `check_fork_cosmetics.py` reports 0 problems.
- Commits: `136270d8` (change, decision record, docs), and the commit that adds this entry.
- At the user's request, fast-forwarded `master` to `halifax-uk-demand-block` and pushed it with this entry.

## 2026-12-03 — Fix: "Break Open the Gibraltar Straits" cancelled itself

- Read-only first: the user reported that the decision cancels itself every time. `game.log` showed "Decision complete" followed within hours by "Decision cancel". Cause: KR's `cancel_trigger` repeats the `available` government check without negating it.
- Branch `gibraltar-cancel-fix` from `master`. The `if`/`else` government check in the `cancel_trigger` of `GER_break_open_gibraltar` is replaced by two `AND` blocks that cancel only when the owner of Gibraltar no longer fits (11 lines marked `# fork 0012`). Decision record: `fork/decisions/0012-gibraltar-decision-cancel-fix.md`; in-game test added to the backlog. Not tested in game.
- Commits: `ba9d115b` (fix, decision record, backlog, AGENTS.md), and `00efd188` (this entry).
- At the user's request, fast-forwarded `master` to `gibraltar-cancel-fix` and pushed it with this entry.

## 2026-12-01 — Black Monday recovery moved to 10 January 1939

- Branch `black-monday-1939` from `master`.
- The user asked for full recovery on 10 January 1939. Level 10 is reached on about 25 March 1936, which leaves 1,021 days. Level 10 now lasts 117 days, and the other eight stages and the drawn-game entry 113 days each. These are the same 19 lines marked `# fork 0007`, plus the two tooltips.
- Decision record 0007 revised: it now shows the KR, first-version and current unlock dates. Not tested in game.
- At the user's request, fast-forwarded `master` to `black-monday-1939` and pushed it with this entry.

## 2026-11-30 — Fix: save-start buildings did nothing

- The user found German buildings at their 1936 levels with the buildings rule on. `error.log`: `fork_save_start_apply_buildings: Invalid Scope ... provided: None`, because the effect was called with no scope in `on_startup`.
- Branch `fix-save-start-scope`: `build_save_start_rules.py` now calls the effect inside `GER = { }` and requires `country_exists = GER`. Regenerated from the save of 2026-11-29; a check confirms both calls are scoped, and the fork checker reports 0 problems. Decision 0008 has a "Fix" section. Not yet tested in game; it needs a new game.
- At the user's request, fast-forwarded `master` to `fix-save-start-scope` and pushed it with this entry.

## 2026-11-30 — Pushed master; no Egyptian–Persian war after the Levant Crisis

- Pushed `master` to `origin` (fast-forward `62714677..31859205`, 26 commits).
- Read-only first, for the user: how the Levant Crisis starts (the Jerusalem and Sinai chain), the Ottoman surrender and the Treaty of Antalya, the Egyptian–Persian war over Iraq, Persia's Gulf decisions, and the Iran rename decision.
- Branch `persia-egypt-no-war`: AI Persia now always accepts Egypt's demand to leave Iraq (`levant_crisis_events.17`), releasing Iraq, so no war follows the treaty. A first version disabled `.16` entirely; at the user's request that was replaced. Decision record: `fork/decisions/0011-no-egypt-persia-war-after-levant.md`. Not tested in game.
- At the user's request, fast-forwarded `master` to `persia-egypt-no-war` and pushed it with this entry.

## 2026-11-30 — Decisions 0008–0010 merged

- At the user's request, merged `save-start-rules` (fast-forward), `austria-federal-names` (`f119c562`) and `finland-peace` (`de89a8ca`) into `master`, keeping both sides of the log conflicts. Not pushed; not tested in game.
- On `master`: `check_fork_cosmetics.py` and `audit_country_names.py` report 0 problems.

## 2026-11-30 — Russia always accepts Finland's peace

- Branch `finland-peace` from `master`.
- Read-only first: KR's Russo-Finnish chain (`russia_foreign_policy_events.40`–`.50`). Finland cedes land and stays independent through `.41`/`.42`, or through German mediation (`.44`–`.47`).
- The user wanted AI Russia to accept Finland's peace every time. The two AI weights in `.41` are now 100 and 0 (two lines marked `# fork 0010`).
- Decision record: `fork/decisions/0010-finland-peace-always-accepted.md`. Not tested in game.

## 2026-11-30 — Austro-Hungarian federal names

- Branch `austria-federal-names` from `master`.
- The Danubian path's name becomes "Danubian Confederation" (the user's choice). The base key `AUS_united_states`, overridden in decision 0001 and also the title of the focus "A Federation of Equals", is back to KR's text.
- The Greater Austria path's name becomes "Imperial Danubian Federation"; its socialist keys "Danubian Republic of Councils" (rule 7).
- Decision record: `fork/decisions/0009-austria-federal-names.md`.
- `audit_country_names.py`: 0 override problems. Not tested in game.

## 2026-11-30 — Game rules: start with a save's progress

- Branch `save-start-rules` from `master`.
- Read the save (Germany, 1940-01-14): 289 technologies, 21 completed Special Projects, 43 owned states. The user accepted the recommendations: a re-runnable tool, Germany only, completed projects only, raise-only buildings in Germany's own states, no doctrines.
- Decision record: `fork/decisions/0008-save-start-rules.md`. New: two game rules, their text, and `fork/tools/build_save_start_rules.py`. The tool writes two effect files that are kept out of git (`.gitignore`), because they describe one campaign.
- Fixed `fork/tools/check_fork_cosmetics.py`, which reported eight false problems for the decision 0006 files.
- Not tested in game; the tests are in `fork/backlog.md`.

## 2026-11-30 — Both feature branches merged

- The user tested `long-war-peace` and `black-monday-faster` in game and reported the tests complete.
- Fast-forwarded `master` to `long-war-peace`, then merged `black-monday-faster` (`b27aa495`). The only conflicts were the new entries in `fork/backlog.md` and this worklog; both sides were kept. Not pushed.
- Backlog sections for decisions 0006 and 0007 marked as tested; `AGENTS.md` lists the upstream files edited so far.

## 2026-11-30 — Faster Black Monday recovery

- Branch `black-monday-faster` from `master` (`long-war-peace` is pushed but not merged).
- The user asked for Black Monday to be fully gone by March 1938 with the card game disabled. Every stage of the automatic chain, and of the drawn-game path, now lasts 78 days instead of 180 and 150, so recovery is complete in about late February 1938.
- Read-only check first: 12 German focuses and Russia's Buy Up Roubles decision, all gated by `GER_economic_health`, now unlock 5–19 months earlier. The user accepted this. Nothing else depends on the timing.
- Decision record: `fork/decisions/0007-black-monday-faster.md`. 19 upstream lines in three German files are marked `# fork 0007`. The "every 150 days" tooltips are overridden in `localisation/replace/zz_fork_black_monday_l_english.yml`.
- Not tested in game; the tests are in `fork/backlog.md`.
- Commits: `bb83bfb1` (decision record), `28675941` (timings and tooltips), and the commit that adds this entry.

## 2026-11-29 — Peace after a long war, fifth Halifax demand

- Branch `long-war-peace` from `master`.
- Design agreed with the user over two rounds of questions: the Union of Britain sues Germany or the Entente after 48 months of war, once France has fallen, while it holds all of Great Britain. Japan sues Germany when an enemy enters Fengtian's pre-war land, ceding Taiwan, South Sakhalin and Dalian to Germany, and offers the Entente a white peace. Ten years of AI protection follow either peace. The new Halifax demand: England only for Britain, Scotland and Wales independent, Lille and Pas-de-Calais to Belgium.
- Decision record: `fork/decisions/0006-long-war-peace.md`. Its context section lists KR's nearby mechanisms (Treaty of London, East Asia peace, Hong Kong and Pacific peace), which stay as they are.
- New fork files: one each in events, scripted triggers, scripted effects, on_actions, AI strategy and localisation. The upstream `events/ENT events (Entente).txt` has 23 lines marked `# fork 0006`. `AGENTS.md` now lists `events/` and `common/ai_strategy/` fork files and the marker convention.
- Verification: a static check (brace balance, event ids, localisation keys, scripted names) and an adversarial review by an Opus sub-agent. Its findings were confirmed against the files and fixed: Scotland and Wales got no cores; KR's event 322 would have handed Lille and Pas-de-Calais to France; cores and the no-war flag were changed even when nothing was transferred; KR's events 330 and 332 did not clear the new flags; and the Entente news options were wrong. Not tested in game; the tests are in `fork/backlog.md`.
- Commits: `966b0b56` (decision record), `74b18ac2` (fork files), `d049fe73` (Entente events), `140d3b37` (this entry, backlog, `AGENTS.md`).
- After review, the user chose to count only Germany's side for Japan's request. The trigger now needs a German-side controller of most of the state, or a partly lost state whose owner fights only Germany's side. The decision record, the event text and the backlog are updated, in the commit that adds this line.

## 2026-11-28 — In-game check of group C

- The user started one new game on `country-names-scripts` and ran it to 1 February 1936 without saving. `error.log` had nothing from the fork, and `game.log` used the fork's names; details in `fork/backlog.md`, "In-game tests".
- Merged `country-names-scripts` into `master` and pushed.

## 2026-11-28 — Script-level names (group C)

- Branch `country-names-scripts` from `master`.
- Decision 0005: eleven fork cosmetics, set by new `zz_fork_` script files for SWE, DEN, NOR, HOL, BEL, PRE, WAL (republics) and IRQ, SKM, YEM, ALB (monarchies). Safety rules: a fork cosmetic is set only when the country has no cosmetic and is not socialist, and only the fork's own cosmetic is ever dropped. Flags were copied (123 files).
- Localisation: 424 keys (382 new), including the localisation-only group C fixes. Some group C cases were left, with reasons in the decision record. The backlog's script-level table was rewritten; `YEM_kingdom` does not exist.
- New tool `fork/tools/check_fork_cosmetics.py`: 0 problems. The audit has 0 override problems; names without a form word went from 115 to 95.
- Not tested in game. The assumptions to confirm are in decision 0005 and in-game test 7 of the backlog.
- Commits: `29431161` (scripts and flags), `f1816bca` (localisation), `6bd12ab3` (checker), `4714bcda` (records), and the commit that adds this entry.

## 2026-11-28 — Backlog: socialist gaps, open names, German colonies

- Branch `backlog-names` from `master`.
- Decision 0003: socialist names for 45 renamed republics (262 keys).
- Decision 0004: the open name questions, researched read-only in three regions and approved by the user; 264 keys changed or added, the rest left with reasons. The German colonies became "Federated Protectorates of Africa" (`MAF`) and "Government-General of Further India and the South Seas" (`GEA`).
- Audit tool: plural and "Realm" form words accepted; names without a form word went from 196 to 115.
- Backlog: four small gaps added; dead keys marked as left on purpose.
- Not tested in game. Script-level cases (group C) are next.
- Commits: `3a709255` (0003), `c6fef9f5` (0004), `6db7dbaf` (audit), `197940e3` (German colonies), and the commit that adds this entry.

## 2026-11-28 — Socialist name form, Bhutan, noreply email

- The user tested the branch in game and reported no problems.
- Rewrote the branch's first four commits to use the GitHub noreply address as author and committer, before the first push; this repository's `user.email` is now that address.
- Decision record `fork/decisions/0002-socialist-name-form.md`: scheme socialist names become "Socialist Republic of X" (186 keys including `_DEF`); the mod's own socialist names stay. Rule 4 in `fork/conventions/naming.md` updated.
- Bhutan: "Kingdom of Bhutan", socialist keys, and "Druk Empire" as the base of `BHU_DRUK` (0001 judgement call 17); removed from the backlog.
- Corrected the `.mod` facts in `AGENTS.md`.
- Commits: `7cb283f9` (socialist form), `ca5c3b12` (Bhutan), and the commit that adds this entry.

## 2026-11-28 — Full official country names

- Created branch `country-full-names` from tag `1.7.2`.
- Set up the fork documentation: `AGENTS.md`, `CLAUDE.md`, `fork/conventions/naming.md`, `fork/backlog.md`, this worklog.
- Added `localisation/replace/zz_fork_country_names_l_english.yml`: 2,600 keys, of which 1,097 override upstream keys and 1,503 are new (922 of the new keys reproduce the current cosmetic fallback).
- Added `fork/data/country_names.tsv` (every key with old value, new value, basis, confidence, new-key flag) and `fork/tools/audit_country_names.py`.
- Decision record: `fork/decisions/0001-country-full-names.md`.
- Verification: the audit reports no problems in the override file (BOM, header, duplicates, quotes, `$REF$`s, upstream-or-new keys). In-game tests are still pending.
- Commits: `b57e2c5c` (docs scaffold), `728ca42e` (override file), `37e4e16d` (audit tool), and the commit that adds the data, decision record, backlog and this entry.
