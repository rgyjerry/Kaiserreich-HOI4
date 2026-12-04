# 0016 — Choose Germany's political route by event

**Status:** accepted and implemented on branch `german-politics-skip` (2026-12-04). Revised the same day: the S-W-R focus completion became a decision. Not tested in game.

## Context

The user plays Germany often and wanted to skip the domestic political mini-games: pick a route at the start, have the route's mini-games settled, and leave no focus, event or decision blocked.

In KR 1.7.2 every German game runs the same opening:

- Day 12 (`history/countries/GER - Germany.txt`): hidden `germany_events.6`, then `germany_events.7` ("Reichstagswahl 1936"). The player runs the election campaign as the SPD or the DVLP (decision category "1936 Election").
- 10 April 1936 (`on_new_term_election`, `common/on_actions/on_actions_Germany.txt`): `germany_schleicher_events.1` always makes Schleicher Reichskanzler. Then `.2` ("Matters of National Stability") starts the Reichstag faction game: two 30-day missions and 14 "Target" decisions, category "Kabinett Schleicher".
- The route splits in that game:
  - the Demokratische Union bloc above 222 seats brings in Müller (`.12`, then `germany_spd_events.1`);
  - the Schwarz-Weiß-Rot bloc above 222 brings in Kleist-Schmenzin (`.13`, then `germany_swr_events.1`);
  - if Schleicher lasts until Red Brunswick (`.40`, history day 311), he passes the Enabling Act (`.41`).
- Goerdeler is not a route of its own. On the Schleicher route, the Bavarian Nullification Crisis (`germany_bavarian_crisis_events.1`, started by five Red General focuses or the 1938 budget vote) ends with one of two outcomes, followed by "The Goerdeler Compromise" (`.7`):
  - Schleicher resigns (`.6`);
  - Schleicher loses the Bundesrat vote (`.23`).
- The Ruhrkampf (`germany_schleicher_events.14`, history day 181) starts on every route. Before the Enabling Act it can bring down Schleicher (`GER_ruhrkampf_escalation`).
- The last splits come after the war:
  - Schleicher's successor turns paternal autocrat in `germany_flavour_events.55` if the New State reached level 6.
  - The S-W-R coalition's DkP or DVLP dominance follows its balance meter (0–100) and the capstone focuses "Foster Volkskonservatismus" or "Abolish Universal Suffrage".
  - SPD or CVP is the player's click in the post-war election (`germany_flavour_events.25`).
- The game rule "The End of March" (`GER_path`) only steers the AI.

The investigation found that jumping straight to an end state would collide with many history-timed events. It used three read-only sub-agents plus the main session, and every finding was checked against the files.

The user chose the following (2026-12-04):
- a hybrid: jump where the state is simple, and settle the rest automatically when it comes;
- the route choice at the January branch point;
- Goerdeler taking over at once;
- the two Demokratische Union outcomes as one choice;
- an adversarial review before commit.

## Decision

### Rule and route choice

- New game rule `fork_ger_politics_skip` ("German Politics: Choose Route by Event") in `common/game_rules/zz_fork_german_politics_rules.txt`. The default is Off; On disables achievements.
- With the rule On and Germany human, `germany_events.6` fires `fork_ger_politics.1` instead of the campaign choice. The options are:
  - Kabinett Schleicher, moderate or hardline;
  - Kabinett Goerdeler;
  - Koalition S-W-R, DkP or DVLP dominant;
  - Demokratische Union;
  - "Let the election campaign decide", which fires `germany_events.7`, so everything runs as in KR.
- Choosing any route skips the campaign. The history-timed Berlin and May Day election events still move the seats.

### All routes

- 28 days after `.2`, `fork_ger_politics.2` removes the two Reichstag missions and the 14 Target decisions. Day 28 comes after the vice-chancellor and Prussia events (`.3` to `.6`; `.5`/`.6` arrive 7 days after the player answers `.4`, which comes on day 7) and before the first Reichstag turn on day 30. With 15 days, a slow answer to `.4` let `.5` or `.6` land after the new government had retired the Prussian minister-presidents (found in review).
- The Ruhrkampf can no longer bring down the government.

### Demokratische Union

- `fork_ger_politics.2` adds LVP, Zentrum, the Polish list and the agrarians to the DU array and fires `.12`, so Müller governs with about 308 seats.
- "Relationships in the Coalition" and "Demand for Action" are never activated.
- The government-fall events `germany_spd_events.52` and `.53` cannot fire. KR already exempts the AI the same way.
- The Brunswick Front activity mission is never activated.
- When the Prussian budget crisis starts (`.15`), `fork_ger_politics.5` wins it 15 days later by firing `.37`, so a Prussia decision taken at once has run its 7 days first. That event also ends the civil-service paralysis, through `.69`.
- The Ruhrkampf ends 60 days after it starts (`fork_ger_politics.3`).

### Schwarz-Weiß-Rot

- `fork_ger_politics.2` adds DkP, agrarians, Zentrum, the Polish list, the liberal splinters and the Guelphs to the S-W-R array (about 253 seats). It retires Hugenberg, as `germany_swr_events.29` does, and fires `.13`.
- The Hugenberg crisis is never started.
- "The Fraying Coalition" (`.32`) and the resignation event (`.46`) cannot fire.
- The Ruhrkampf ends after 60 days.
- A new decision, "Settle the Coalition's Course" (`fork_ger_politics_swr_course`, `common/decisions/zz_fork_german_politics_decisions.txt`), is added to KR's category "Die Konservative Revolution". It costs nothing, the AI never takes it, and it can be taken once "Die Konservative Revolution" is available (economic health −5 or better) while Kleist-Schmenzin governs. It fires `fork_ger_politics.4`, which sets the balance to 0 (DkP) or 100 (DVLP), completes the focuses up to the capstone with their rewards, and sets the balance again:
  - DkP: "Die Konservative Revolution", "New German Conservatism", "Expand Cross-Partisan Cooperation", "New Prussian-Imperial Partnership", "Carrot-and-Stick Federalism", "Foster Volkskonservatismus";
  - DVLP: "Die Konservative Revolution", "Organic Statehood", "Vanquish Decadent Democracy", "Abolish Universal Suffrage".

### Schleicher (both outcomes) and Goerdeler

- On the Schleicher routes Schleicher stays in office. On the Goerdeler route `fork_ger_politics.2` sets `GER_bavaria_has_sued_schleicher` and fires `germany_bavarian_crisis_events.6`: Schleicher resigns, and "The Goerdeler Compromise" (`.7`) follows 10 days later. As after the compromise in KR, `GER_goerdeler_compromise` keeps the five Red General focuses that start the Bavarian crisis, their children and "The Schleicher Constitution" closed for good, and the focuses that need Schleicher in office ("The Gewerkschaftsbund" line, "National Unity Front") cannot be taken either. The texts of `.6` and `.7` speak of a Bavarian challenge that has not happened.
- Red Brunswick and the Enabling Act come as in KR; `.40` and `.41` need only an authoritarian democrat government, so they also fire under Goerdeler.
- In `.42` the Reichsexekution on Brunswick succeeds at once (`.43`):
  - Ruhrkampf strength is set to 0;
  - "Escalate Ruhrkampf Suppression" is marked done without its reward;
  - so the Ruhrkampf ends the way KR ends it (`GER_end_ruhrkampf_if_applicable`, then `.39`), and its two follow-up focuses stay reachable.
- **Moderate and hardline:** when Bavaria declares nullification (`germany_bavarian_crisis_events.4`), "Bavaria's Defeat" (`.24`) follows a week later.
  - Moderate: the New State cannot rise above level 5 (`GER_increase_new_state`).
  - Hardline: `germany_flavour_events.55` turns the government paternal autocrat whatever the New State level.

## Upstream edits

Every added line ends with `# fork 0016`. Where an existing KR line is wrapped in an `if`, the KR line itself is unchanged.

- `events/GER events (Germany Domestic).txt`:
  - `germany_events.6` (its `after` block);
  - `germany_schleicher_events.2`, `.14`, `.42`;
  - `germany_bavarian_crisis_events.4`;
  - `germany_swr_events.1`, `.32`, `.46`;
  - `germany_spd_events.1`, `.2`, `.15`, `.46`, `.52`, `.53`, `.57`;
  - `germany_flavour_events.55`.
- `common/decisions/GER decisions (Germany).txt`: the two government-fall branches of `GER_ruhrkampf_escalation`.
- `common/scripted_effects/GER effects (Germany).txt`: `GER_increase_new_state`. The one-line limit of the level 5 → 6 step became a block.

## What is left to the player

- Economic, military and foreign focuses, decisions and events.
- Most political focus trees:
  - Schleicher's Red General focuses and decisions. Most are economic or military, and five of them start the Bavarian crisis. (On the Goerdeler route most are closed, see above.)
  - The Demokratische Union focus tree: coalition demand ladders, welfare state, constitution.
  - The S-W-R focuses outside the path to the capstone. Until the player takes "Settle the Coalition's Course", the Kleist line ("Restore the Privy Civil Cabinet", "Engine of the Conservative Revolution", "Suum Cuique", which need a balanced coalition and no capstone) and the other wing's focuses can be taken as in KR; the decision then closes them, as reaching the capstone does in KR. A first version completed the capstone automatically as soon as the tree opened, which closed them at once (found in review); the user chose the decision instead (2026-12-04).
- The agrarian decisions on every route (the Agrarian Crisis), the anti-socialist and anti-sedition laws, the Iron Front, and civil-service reform.
- Schleicher's cabinet-phase focuses ("The Man in the High Castle" and its branch). They need the Reichstag game flag, so, as in KR, they close with the Enabling Act. Until then the "Kabinett Schleicher" decision category stays visible but empty on the Schleicher and Goerdeler routes.

## Assumptions to test in game

- `unlock_national_focus` marks a focus done without its reward, and `complete_national_focus` runs the reward. KR uses both this way in `germany_swr_events.23`.
- `remove_targeted_decision` removes the 14 Target decisions and the six Prussian decisions.
- The hidden `germany_events.6` runs its `after` block for a human, so the route event appears.
- On the S-W-R route the decision becomes available once economic health reaches −5. With decision 0007's Black Monday timing that is about October 1937. The category is visible only while Ulrich von Hassell is the political advisor; if he is dismissed, the decision is hidden and the capstone focuses must be taken by hand.
- `complete_national_focus` or `unlock_national_focus` on a focus the player is researching at that moment ("Die Konservative Revolution" on the S-W-R route, "Escalate Ruhrkampf Suppression" on any route) gives its reward once and frees the focus slot (found in review; not verified).
