# Backlog

Open work for the fork. Each item says what is unresolved and what would settle it. Check items against the current files before acting; this list can go stale after upstream updates.

## Script-level cases (country names)

Decision 0005 (`fork/decisions/0005-script-level-names.md`) settled group C:
- **Fork cosmetics set by script:** SWE, DEN, NOR, HOL, BEL, PRE, WAL (republics); IRQ, SKM, YEM, ALB (monarchies).
- **Localisation only:** TUN, PTH, BRI, CAT, BAS, TUS, LOM, GAL, `LOM_duchy`, `GEO_TCU`, `BRA_empire`, `ALB_kingdom`, `GEO_kingdom`, `MDR_DRAV`, `HEJ_personal_union`, `NFA_state`, `SPA_carlists_kingdom`, `PUE_paternal_autocrat`.
- **Left on purpose:** `SAF_socialist_civil_war`, `SIA_Royalist`, `SIA_Parliament`, `USA_ACW`, POR, `NOR_greater_norway`, HAW, `OTT_client`. The decision record gives the reason for each.

Still open:

| Tag / key | Situation | Why it is open |
|---|---|---|
| IRQ under the monarchy, authoritarian democrat | al-Gaylani leads, so `is_monarchy` is false and the map shows "Iraqi Republic" | no reliable script marker for the Iraqi monarchy was found |
| BEL with KR's `BEL` cosmetic | an annexation integration can give BEL that cosmetic, which keeps "Kingdom of Belgium" in a republic | the safety rules forbid replacing a KR cosmetic |
| BAY, NGF | monarchy (Rupprecht) and republic | player-only branches; Rupprecht has no `monarch` variable |
| FLA, BUK, NIC | monarchy/republic or revolution/state share keys | player-only or no name source |
| VOL, IVO, SIE, BOT, UGA, MLW, EQG `paternal_autocrat` | short name kept for a colonial situation that does not exist (KR allows colonial autonomy only for DEI, GEA, MAF) | could take rule 4 names in a separate decision |

## In-game tests

On 2026-11-28 the user played with the branch and reported no problems; which of the checks below that covered was not recorded.

Second test, 2026-11-28, branch `country-names-scripts`: a new game run to 1 February 1936, read through `logs/`.
- `error.log` (12 lines) has nothing from the fork; its only entries are Kaiserreich's own deprecated `on_ruling_party_change_immediate` and the usual "GetOccupationLaw" notices.
- `setup.log` shows the fork's on_actions file loaded with its `on_weekly_<TAG>` blocks.
- `game.log` names countries with fork names (e.g. "Federated Protectorates of Africa", "Government-General of Further India and the South Seas", "Kingdom of the Netherlands", "Kingdom of Denmark", "MinGan Provisional Government"). So check 1 is confirmed, and the start-state part of check 7.

1. **Override precedence** (confirmed 2026-11-28). Does `localisation/replace/` override KR's own keys, not only vanilla ones? Start a game and check Sweden ("Kingdom of Sweden"), Yunnan ("Yunnan Provincial Government") and Mittelafrika ("German Central Africa") on the map and in the diplomacy screen.
2. **Cosmetic fallback.** For a cosmetic with no keys, does the engine fall back to the owner tag's names (the assumption behind the `$TAG_*$` keys)? Check Portugal at start (`POR_monarchy`, "Kingdom of Portugal") and Persia (`PER_monarchy`, "Sublime State of Persia").
3. **Swiss flag cosmetics** (`SWI_cross`, `SWI_shield`, `SWI_sunburst`, `SWI_tricolour`, `SWI_tricolour_gear`): the name still reads "Swiss Confederation" after a flag change.
4. **Subject mode.** A Chinese warlord as a subject shows "<Region> Provincial Government".
5. **Spot checks on the map:** Brazil, Bulgaria ("Tsardom of Bulgaria"), Mongolia ("Bogd Khanate of Mongolia"), Tibet ("Ganden Phodrang"), Greece ("Hellenic Republic"), Serbia ("Serbian Republic"), the German military administration in France.
6. **`_DEF` in sentences.** Read a few event and news texts that use `[GetNameDef]`, including names without an article ("German Central Africa").
7. **Fork cosmetics (decision 0005).** `error.log` has no lines about `zz_fork_*` files, `fork_*` triggers or effects, or `*_fork_*` flags. At start, Sweden, Denmark and Norway still read as kingdoms, and the Netherlands as "Kingdom of the Netherlands". The assumptions listed in decision 0005 (retired characters, `has_cosmetic_tag = BEL`, cosmetic flags and colours, `on_weekly_<TAG>`) still need a test; a console `set_cosmetic_tag` or a republic path would show them.

### Long-war peace and the Halifax partition (decision 0006)

Tested by the user on 2026-11-30, who reported the tests complete; which checks were covered was not recorded. To repeat: set up each case with the console or a long AI run, then read `logs/error.log` and `logs/game.log`.

1. `error.log` has no lines about `zz_fork_long_war_peace_*`, `fork_peace.*` events or `fork_halifax_*` effects at start-up.
2. **Union of Britain and Germany.** Once France has capitulated and the war has lasted 48 months, with all of Great Britain under British control, `fork_peace.1` fires for `ENG`; accepting gives the white peace, `ENG` leaves the Third Internationale, the remaining members capitulate, and a peace conference opens (the decision record's main open assumption). Repeat against the Entente (`fork_peace.11`). For each recipient, refuse and verify that the weekly check waits for the 365-day cooldown.
3. **Japan and Germany** (revised 2026-12-09). Check that a German-side advance into a state Fengtian owned on 1 January 1936 fires `fork_peace.21`. Check that an advance into a later Fengtian conquest (Linyi or Weixian) and an advance by Russia or a non-allied Chinese country into an opening state leave it inactive. Refuse Japan's offer and keep the trigger conditions true through several weekly checks, including after saving and reloading. A fresh offer is eligible only after the 365-day cooldown expires. On Germany's acceptance: Japan's subjects become independent, the Co-Prosperity Sphere is dissolved, Japan and the freed subjects are at peace with everyone except the Entente (China included), Taiwan, South Sakhalin and Dalian go to Germany, and the other former members (Fengtian, if it was not a subject) are still at war with Germany and have not capitulated. When Japan is also at war with the Entente: Germany's acceptance leaves that war running, and only then does the Entente get its offer (`fork_peace.32`); its acceptance brings Japan and the freed subjects peace with the Entente's side. If Germany refuses, the Entente gets no offer.
4. **Ten-year protection.** After either peace, AI nations do not declare war on `ENG` or `JAP` (watch for a few in-game years).
5. **Halifax fifth demand.** With each game rule, the demand appears in "Our Demands", the Entente's answer follows the rule, and after the war `entente_events.323` releases Scotland and Wales and `entente_events.322` gives Lille and Pas-de-Calais to Belgium.

### Faster Black Monday recovery (decision 0007)

Tested by the user on 2026-11-30, who reported the tests complete; which checks were covered was not recorded. To repeat: start a game with "Card Game Disabled" and play Germany to 1938:
1. Revised 2026-12-01, not yet tested: level 10 lasts 117 days, then one level every 113 days. The tooltip says "about every 113 days", and Black Monday is gone on about 10 January 1939.
2. Focuses gated by economic health (for example Vitalise Heavy Industry at −7) become available at the dates in the decision record.
3. A drawn card game (default rule) also steps down every 113 days.

### Start with a save's progress (decision 0008)

First test, 2026-11-30: the buildings did not change, because of the scope bug recorded in decision 0008, "Fix". The fix is not yet tested. Check `error.log` for the "Invalid Scope" line first. Run `python3 -I fork/tools/build_save_start_rules.py`, start a new game with the two rules on, and check:
1. `error.log` has nothing about `zz_fork_save_start_*` files, `set_building_level` or `complete_special_project`.
2. Germany has the save's technologies on 1 January 1936 (spot-check the jet engines, radar and nuclear lines) and the 21 Special Projects completed.
3. East Prussia (state 5) has air base 10, anti-air 5, radar 6 and infrastructure 5; no German building is lower than at a normal start.
4. With both rules off, nothing changes.

### Russia accepts Finland's peace (decision 0010)

Not tested in game. With AI Russia and Finland at war alone, take Viipuri and push Finland past 30% surrender. Check that "Finland Sues for Peace" is accepted and that Finland cedes Viipuri and the Russian-claimed states, staying independent.

### AI Persia gives Iraq up after the Levant Crisis (decision 0011)

Not tested in game. In a Levant Crisis where AI Persia fights the Ottomans and gains Baghdad, check after the Ottoman surrender that Persia answers Egypt's demand with "We cannot fight them", that Iraq is released, and that no war follows.

### "Break Open the Gibraltar Straits" no longer cancels itself (decision 0012)

Not tested in game. With Germany as faction leader and Gibraltar (118) held by a socialist or dictatorial owner (socialist only, if Germany's government is not elected), take the decision and check:
1. `game.log` has no "Decision cancel GER_break_open_gibraltar" right after "Decision complete".
2. After 20 days Germany gets a claim on Gibraltar and is at war with its owner.
3. `error.log` has no line about `GER_break_open_gibraltar`.
4. The decision is still cancelled when the owner changes to a government that no longer fits, or signs a non-aggression pact with Germany.

### The United Kingdom cannot demand Scotland or Wales after Halifax (decision 0013)

Not tested in game. After a Halifax partition that releases Scotland and Wales, with the restored United Kingdom at peace and owning England:
1. The decision "Demand [country]" is not listed for Scotland or Wales; it still is for Northern Ireland if that applies.
2. In a save made before decision 0013, within a week of loading, `fork_halifax_released_SCO` and `fork_halifax_released_WLS` are set (check with the console or the next save).
3. `error.log` has no line about `fork_halifax_blocks_uk_demand` or `zz_fork_halifax_uk_*`.
4. With Germany at war with the Entente (so `fork_halifax_partition_in_force` is cleared), British AI countries (original tag `IMP`, `ENG` or `GBP`) still do not declare war on Scotland or Wales over a few in-game years.

### Stronger Russia game rule (decision 0014)

Not tested in game. Start a German game with "Stronger Russia" on "Strong", then again on "Very Strong", and check on 1 January 1936:
1. `error.log` has nothing about `zz_fork_stronger_russia_*` files, `set_building_level`, `add_building_construction` or `add_resource`.
2. Russia has the national spirit "Russian Rearmament" (or "Total Russian Rearmament"), with the recruitable-population and factory-output bonuses shown.
3. Every Russian state has infrastructure 5.
4. Russia has 50 + 50 (or 90 + 90) more civilian and military factories than at a normal start (83 in KR 1.7.2: 50 civilian, 33 military), mostly in European states; if fewer, note how many.
5. Perm, Ekaterinburg, Chelyabinsk and Ufa show the extra rubber and coal.
6. With the rule off, or when playing Russia, nothing changes.
7. Later in the game, Russia's production screen shows more fighter lines than without the rule.

### Treaty of Moscow terms (decision 0015)

Not tested in game. Play Germany to a Russian defeat (or set it up with the console) until "The Treaty of Moscow" fires, then check:
1. `error.log` has nothing about `zz_fork_treaty_of_moscow_*` files, `fork_tom_*` effects or the `*_fork_*` flags.
2. Dagestan, Chechnya, Terek, Vladikavkaz, Ekaterinodar, Novorossiysk, Stavropol, Elista and Velikoknyazhesk belong to the "Ciscaucasian Federation", with its flag, guaranteed by Germany, and none of them is in the peace conference.
3. Rostov is in the conference; Ekaterinodar and Novorossiysk are not.
4. Russian-owned Kazakh land (and Turkestani, Bukharan or Khivan land, if Russia took any) belongs to those countries, even when Russia was at war with one of them.
5. Vladivostok, Khabarovsk, Nikolayevsk, Amur and Blagoveshchensk belong to the "Amur-Ussuri Republic", at peace with Russia and with a non-aggression pact.
6. Over a few in-game years, the new Russia does not attack or annex it: the focus "Siberian Ultimatum" is bypassed and "Ultimatum from Boldyrev" does not appear.
7. Petrograd belongs to the "Free City of Saint Petersburg", with its anchor flag and gold map colour, led by Pyotr Dolgorukov (Kadets), guaranteed by Germany, with a non-aggression pact with Russia; Russia does not attack it later.
8. Start a new game (the tag `SPB` is new) and check `error.log` for lines about `SPB` or `01_fork_countries.txt`.

### Choose Germany's political route by event (decision 0016)

Not tested in game. Start a new game as Germany with "German Politics: Choose Route by Event" on, once per route, and check:
1. `error.log` has nothing about `zz_fork_german_politics_*` files, `fork_ger_politics` events or effects, `remove_targeted_decision`, `unlock_national_focus` or `complete_national_focus`.
2. In mid-January 1936 "The Road Ahead" appears instead of "Reichstagswahl 1936"; "Let the election campaign decide" brings the normal campaign. With the rule off, or with Germany AI, nothing changes.
3. On every route, about a month after the April election the "Kabinett Schleicher" missions and Target decisions are gone, and the Ruhrkampf never brings the government down.
4. Demokratische Union (about a month after the election): Müller governs with LVP, Zentrum, the Polish list and the agrarians; no "Relationships in the Coalition" or "Demand for Action"; the Ruhrkampf ends about two months after it starts and "Escalate Ruhrkampf Suppression" shows as done; the Prussian budget crisis ends with "Turning a New Leaf" two weeks after it starts and the Government Paralysis modifier goes; the government never falls to Schwander.
5. Schwarz-Weiß-Rot: Kleist-Schmenzin governs with a majority (about 253 seats); no Hugenberg events; Hugenberg is retired; from about October 1937 the decision "Settle the Coalition's Course" is available in "Die Konservative Revolution" (and the Kleist line can be taken before it); taking it fires "The Conservative Revolution", which completes the focuses up to "Foster Volkskonservatismus" (DkP) or "Abolish Universal Suffrage" (DVLP), Ulrich von Hassell's trait is the matching "DVLP Chairman" extreme, and Kleist-Schmenzin has the "Harbinger of Normalcy" or "Harbinger of Reaction" trait.
6. Schleicher (both) and Goerdeler: Red Brunswick and "The Enabling Act" fire in November 1936; "End of the Brunswick Revolution" follows at once with no Brunswick mission, and the Ruhrkampf ends. Goerdeler: "The Goerdeler Compromise" comes about five weeks after the election, and Red Brunswick still fires under Goerdeler.
   Also: start researching a focus on the S-W-R path before taking the decision, or "Escalate Ruhrkampf Suppression" just before the automatic step, and check that the reward comes once and the focus slot is freed.
7. Schleicher moderate and hardline: if Bavaria declares nullification, "Bavaria's Defeat" follows a week later. Moderate: the fifth New State decision does not add "The New State" level 6. Hardline: after "The Schleicher Constitution", "The Reichskanzler's Resignation" makes the government paternal autocrat even below level 6.
8. No focus or decision of the chosen route is left unavailable that would be available in KR at the same point (compare with the decision record's list of what is left to the player).

### Russo-Finnish war before the Second Weltkrieg (decision 0017)

Not tested in game. Play Germany with Finland out of every faction (or use the console to make it leave the Reichspakt), keep Germany's guarantee off Finland, and check:
1. `error.log` has nothing about `zz_fork_finland_war_events.txt`, `fork_finwar` events, `set_rule` or `clear_rule`.
2. Soon after 1 January 1938 (if the Second Weltkrieg has not begun), Finland receives "Moscow Demands Border Adjustment", refuses, and Russia declares war ("Finland Refuses Demands"); Germany gets no appeal for help.
3. No "Crush the Finns" or "Survive" mission is running; Finland cannot join a faction while the war lasts (try inviting it to the Reichspakt).
4. When Finland has lost Viipuri and passed 30% surrender progress, it asks for peace ("The Russians are Winning"), Russia accepts, Finland cedes Viipuri and the Russian-claimed states, the war ends (no lingering Russo-Finnish war) and Finland stays independent; afterwards it can join factions again.
5. If Russia stalls, Finland still sues for peace a year after the war began.
6. With Germany guaranteeing Finland, or Finland in a faction, nothing happens; with Russia played by a human, nothing happens.

### Brest starts in Poland, Polesia in Belarus (decision 0019)

Not tested in game. Start a new game and check:
1. `error.log` has nothing about states 93 or 997, `UKR_great_western`, `UKR_secure_brest` or the Ukrainian revolt events.
2. Brest belongs to Poland (Polish and Ukrainian cores) and Polesia to Belarus (Belarusian and Ukrainian cores).
3. As Ukraine: "Great Western Railway" can be taken without Brest and builds a level-2 railway from Kyiv into Volhynia.
4. If the peasant revolt (VDR) breaks out: no "Rebels in Brest and Polesia" event, no "Secure Brest" decision on Brest, and neither state becomes a demilitarised zone.

### "Defence of the Motherland" for AI Russia (decision 0020)

Not tested in game. With Germany at war with an AI Russia:
1. `error.log` has nothing about `zz_fork_russia_homeland_*` files or `fork_rus_homeland_defence`.
2. Before 1943 an occupied Russian state gives nothing; from 1 January 1943 (within a week) Russia shows "Defence of the Motherland" if an enemy holds any Russian state outside Murmansk, Petsamo, White Karelia, Olonets and Karelia.
3. Holding only those five states (e.g. from Finland) gives nothing.
4. The spirit stays after Russia retakes its land and goes once Russia makes peace.

### Military government after the Treaty of Moscow (decision 0021)

Not tested in game. Defeat a Savinkov Russia as Germany (with branch `savinkov-bomb` merged, the death reads as a bomb plot) until the Treaty of Moscow, then check:
1. `error.log` has nothing about `zz_fork_postwar_junta_*` files, `fork_junta` or `fork_postwar_junta_*`.
2. The new Russia keeps the ruling party KR chose (by Germany's government), but its leader is Wrangel (if he led the coup) or Markov, elections are off, and it has "Republic Under Watch".
3. Its political focuses (e.g. "Agreement with the Army", the party branch) can be taken as in KR.
4. Wrangel's regency ("Wrangel's Regency" monarchist event) does not fire after the treaty.
5. Two years later "The Generals Step Aside" fires; the general is no longer leader, the party's own leader returns, and elections are allowed.
6. With Boldyrev's Free Russian Army allied to Germany, or a Russia that did not lose Savinkov to the coup, nothing changes.

### The Finnish king in Saint Petersburg (decision 0022)

Not tested in game. Run Germany to the Treaty of Moscow twice: once with the Kingdom of Finland intact, once after a 1936 Finnish revolution (or with the console: `drop_cosmetic_tag` on Finland), and check:
1. `error.log` has nothing about `fork_spb_*` triggers or effects or `zz_fork_spb_on_actions.txt`.
2. Kingdom intact: the Free City is led by Pyotr Dolgorukov, as before.
3. Kingdom gone: the city is led by Fredrik Kaarle I (before about June 1940) or Väinö I, as authoritarian democrat, with elections allowed; the name stays "Free City of Saint Petersburg".
4. If the kingdom goes later, the king takes over within a week; if Fredrik Kaarle dies while leading the city, Väinö I succeeds him.

## Unresolved questions

- Dead or orphan keys left in place: `LIB_GER_subject`, `TRK_subject_RUS`, upstream `FRP_governorate_paternal_autocrat*`. Decided on 2026-11-28 to leave them: nothing shows them, and removing an upstream key is not possible from an override file.
- The audit lists 95 name keys (as of decision 0005) that still lack a government-form word; most are the cases above, descriptors kept on purpose, or minor cosmetics (run `python3 -I fork/tools/audit_country_names.py --short`).

### Treaty settlement regression checks (decision 0030)

These checks supersede the conflicting portions of 0015, 0021 and 0022 above. In-game tests remain open.

1. With a monarchist German victor and a post-coup junta, check for the Russian Republic, a military leader, no imperial popularity and an elected civilian government after 730 days. Repeat with Boldyrev and without the coup to check the original routes.
2. With protected FER, check the regional branch without Irkutsk and the industrial and military focuses. Verify that the rival government and Moscow focuses stay closed. Load a rival-government save with an active Last Crusade and check the weekly cleanup, claims and independence through the former deadline. Confirm the unprotected route still works.
3. Release SPB with Finland still a kingdom, after the kingdom falls, and after Fredrik Kaarle dies. Check Dolgorukov, Fredrik Kaarle and Väinö respectively. Check succession after a transfer, error logs for invalid scopes, and that later elections are respected.
