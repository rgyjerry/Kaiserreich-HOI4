# 0006 — Peace after a long war, and a fifth Halifax demand

**Status:** accepted and implemented on branch `long-war-peace` (2026-11-29). Not tested in game.

## Context

KR 1.7.2 has no way for the Union of Britain to sue for peace on its own initiative, or for Japan to sue Germany when the war turns against it. The user designed four additions over two rounds of questions on 2026-11-29: a peace request from the Union of Britain, a peace request from Japan, a 10-year protection from AI wars after either peace, and a fifth German demand at the Halifax Conference.

Related KR mechanisms that stay as they are:

- **Treaty of London** (`events/00 Capitulation events 1.txt`, `capitulation_events.30`–`.35`; trigger `treaty_of_london_trigger` in `common/scripted_triggers/00_scripted_peace_triggers.txt`). Germany, not Britain, offers it, once, after France falls, when Germany is below 20% surrender progress. Both can now fire; whichever comes first ends the war, and the other's conditions then fail.
- **East Asia peace** (`events/01 East Asia Peace events.txt`): Germany gives up in Asia when it loses its last Asian base. This is the opposite case.
- **Hong Kong and Pacific peace** (`entente_events.343`–`.351`): Japan or China, as the winner, offers peace to the Entente.
- **Offer Peace to China / Offer Peace to [Russia]** (`common/decisions/JAP decisions (Japan).txt`): Japan, when losing, against China or Russia.

## 1. The Union of Britain sues for peace

Checked every week for `ENG`, separately against Germany (`GER`) and against the Entente leader (`ENT`, KR's tag alias for `KR_entente_leader`).

Conditions, all at once:
- `war_length_with` the opponent is at least 48 months;
- the Commune of France (`FRA`) has capitulated or does not exist;
- `ENG` fully controls each state on the island of Great Britain: 1108, 1121, 1122, 1123, 120, 121, 122, 123, 125, 126, 127, 128, 129, 130, 131, 132, 133, 136, 338, 957 (the start-date `ENG` states, without Isle of Man 1124, Orkney & Shetland 938, Ascension 703 and Saint Helena 704);
- `ENG` has not capitulated, and no request to that opponent is waiting or in its 365-day cooldown.

Then `ENG` gets an event. AI: always sends. A player can decline. Either answer starts the 365-day cooldown, so the question returns at most once a year.

The opponent decides. AI: always accepts. On acceptance:
1. The other members of `ENG`'s faction still at war with the opponent are marked.
2. `ENG` leaves its faction; if it leads it, the faction is dismantled.
3. `ENG` and the opponent's side make a white peace (KR's `white_peace_with_ROOT`).
4. The marked countries get KR's `force_capitulate` (the `ready_to_surrender` idea for 15 days), so the war should end in a peace conference.
5. The 10-year protection for `ENG` starts (section 3), and a world news event fires.

## 2. Japan sues Germany

Checked every week for `JAP`.

- **Fengtian's opening territory** is the 11 states that `history/states` assigns to `FNG` on 1 January 1936. They are Andong (328), Rehe (610), Qiqihar (714), Liaobei (715), Liaoning (716), Hejiang (717), Aigun (883), Songling (884), Songjiang (885), Jilin (886) and Barga (996). The trigger checks this fixed list. Later conquests such as Linyi and Weixian are outside the list.
- **Trigger:** `JAP` and `GER` are at war, `JAP` has not capitulated, there is no waiting request or cooldown, and Germany's side (`GER` or a country `is_ally_with = GER`) has entered an opening state whose current owner is not at war with Japan. Only Germany's side counts (the user's choice, 2026-11-29, after review): a Russian or non-allied Chinese advance into Manchuria does not trigger the request. The engine has no trigger for who controls each province of a state, so "entered" means either:
  - a German-side country controls most of the state (`controller`); or
  - the state is not fully controlled by its owner, and every enemy of the owner is on Germany's side, so the missing provinces can only be German-held.

  When the owner also fights someone else, a German-side foothold smaller than half the state is therefore not seen.
- `JAP` gets an event (AI always sends; a player can decline; 365-day cooldown). It goes to `GER`, and to `ENT` if Japan is at war with the Entente leader.
- **Germany accepts** (AI always):
  - every country on Japan's side (`JAP` and everyone `is_ally_with = JAP`) makes a white peace with every country on Germany's side (`GER` and everyone `is_ally_with = GER`) except Chinese governments (`is_chinese_tag`; Mongolia, Tibet and the other non-Chinese tags of `is_tag_in_china_area` do make peace). KR's faction-wide `white_peace_with_ROOT` is not used here, because its clean-up step would also end the war with Germany's Chinese allies.
  - Fengtian is on Japan's side, so it makes peace with Germany and stays in the Co-Prosperity Sphere. Japan and Fengtian keep fighting China, and anything they occupy in China stays occupied.
  - Taiwan (524), South Sakhalin (537) and Dalian (745), where still owned by `JAP`, go to `GER`. Korea stays Japanese.
- **The Entente accepts** (AI always): KR's faction-wide white peace, no territory.
- Either acceptance starts the 10-year protection for `JAP`, and a world news event fires.

### Revision: Japan leaves the war alone (2026-12-04)

The user changed the terms after reading them: Japan alone should leave the war and dissolve the Co-Prosperity Sphere, while the other members keep fighting and do not surrender. The user then chose (1) Japan leaves every war it is fighting, not only the war with Germany's side; (2) Japan's subject states are freed and also make a white peace; (3) the cession of Taiwan, South Sakhalin and Dalian and the 10-year protection stay; (4) the Entente branch follows the same rules.

This replaces the two acceptance bullets above:

- New effect `fork_peace_JAP_leave_sphere`: every subject of Japan is set free (`autonomy_free`) and flagged `fork_peace_JAP_freed_subject`; then Japan dissolves its faction (`dismantle_faction`), or leaves it if it is only a member.
- **Germany accepts:** after that, Japan and its freed subjects make a white peace with every country they are at war with, Chinese governments included (the Entente: see "Order" below). Former faction members that were not Japanese subjects, Fengtian included unless it was a subject, keep all their wars. Taiwan, South Sakhalin and Dalian still go to `GER`, Korea stays Japanese.
- **The Entente accepts:** Japan and its freed subjects make peace only with the Entente leader and its allies. KR's faction-wide `white_peace_with_ROOT` is no longer used. No territory changes.
- Either acceptance still starts the 10-year protection.
- Event and news texts (`fork_peace.21`, `.22`, `.23`, `.25`, `.32`, `.33`, `.35`) and the two tooltips describe the new terms.

**Order (2026-12-04, same day):** the user then required that the Entente can accept only after Germany has. Japan's request (`fork_peace.21`) now goes to Germany alone. When Germany accepts, Japan and its freed subjects make peace with every enemy except the Entente leader and its allies; Japan's notice of acceptance (`fork_peace.23`) then sends the Entente its offer (`fork_peace.32`) if Japan is still at war with it, so the event's FROM stays Japan. If the Entente accepts, Japan and the subjects it freed (flagged for 60 days) make peace with the Entente's side; the faction is already dissolved. If Germany refuses, the Entente is never asked. If the Entente refuses, it is not asked again: Japan's weekly request needs a war with Germany, which is over.

**Trigger and cooldown revision (2026-12-09).** The old trigger recorded ownership when Germany and Japan went to war, which could include later Fengtian conquests. The fixed list removes the need for a war-start snapshot, so older saves use the new territorial filter as soon as they load. Japan's cooldown and both British cooldowns now set a flag to `value = 1` for 365 days. The weekly checks require a positive flag value to block a request.

Limits of the revision: whether the remaining members' wars survive when Japan, the leader of its side, leaves them needs an in-game test; nothing in the effect makes anyone surrender, but they can still capitulate in the normal way.

## 3. Ten-year protection

`common/ai_strategy/zz_fork_long_war_peace.txt`: while the timed global flag `fork_peace_protect_ENG` or `fork_peace_protect_JAP` (3,650 days) is set, every other AI country has `declare_war` −10000 against that tag, the KR pattern from `common/ai_strategy/china.txt`. This covers the faction that just made peace. It does not stop players, or wars declared by KR's events, focuses and decision effects.

## 4. Halifax Conference: fifth German demand

A new option in "Our Demands" (`entente_events.305`): Canada (or the restored United Kingdom) gets back only England, Scotland and Wales become independent, and France cedes Lille (980) and Pas-de-Calais (17) to Belgium. It can be combined with the other four demands. It needs the French exiles (`NFA`) and a British Entente member (`GBR` or `CAN`) in the Entente, and Germany not at war with `NFA`.

- `ENT` decides (`fork_peace.41`). AI: refuses 60, agrees 40; never refuses under "Favour the Reichspakt".
- On a refusal Germany decides (`fork_peace.42`): end the conference (AI 25, never under "Favour the Entente") or put the demand aside (75, −25 political power). These match KR's Northern Ireland chain (`entente_events.316`–`.318`).
- On agreement, a major event (`fork_peace.43`) returns Germany to "Our Demands".
- "The Conference Fails" still stops the conference from starting.

**When it is carried out:** in KR's two hand-back events, before their own transfers.
- `entente_events.323` ("Returning British Territory"): `fork_halifax_partition_britain`. The owner's Scottish states (`is_scotland`, region 3) go to `SCO`, and its Welsh states (`is_wales`, 122 and 957) to `WLS`. Each transferred state loses the cores and claims of `IMP` and `ENG` and gets a core of the new owner. A newly created country gets `SCO_set_up_government` or `WLS_set_up_government` (KR's defaults, from the releaser's ideology) and the releaser's technology. Neither country is made a subject or put in a faction. An existing `SCO` or `WLS` at war with the owner is skipped.
- `entente_events.322` ("Returning French Territory"): `fork_halifax_partition_france`. Lille and Pas-de-Calais, where owned by that country, go to the Belgian tag alias `BLG` (Flanders or Wallonia carrying the `BEL` cosmetic, else `BEL`). If `BLG` does not exist they go to `WAL`, then `FLA`. A recipient at war with the owner is skipped. Each transferred state loses the cores and claims of `NFA` and `FRA` and gets a core of the recipient. Without that core, KR's 322 would fire again for the recipient (Belgium starts as a German puppet, so it counts as Germany's ally) and event 329 would hand both states to France.
- Only states that are actually transferred are changed. `fork_halifax_partition_in_force` is set only when something was transferred.
- While that flag is set, AI countries with original tag `IMP` or `NFA` get `declare_war` −10000 against `SCO`, `WLS` and `GER`. Germany's betrayal option in either hand-back event (`322.b`, `323.b`) clears the flag, as do KR's two events that cancel the Halifax terms: Germany's capitulation (`330`) and a war between Germany and the Entente (`332`). The removed cores and claims are not given back.
- Decision 0013 adds permanent flags `fork_halifax_released_SCO` and `fork_halifax_released_WLS` here, and hides KR's "Demand" decision of the United Kingdom (`GBR_demand_uk_state`) for a country the partition released.

## Upstream edits

All in `events/ENT events (Entente).txt`. HOI4 cannot override a single event from another file, so they are needed. Each is marked `# fork 0006`.

- `305`: the fifth demand flag added to the four title and description conditions and to option `.g`; new option `.fork_partition`.
- `320`: a description for `ENT_fork_refuse_partition`.
- `322.a`, `323.a`: call the partition effect first.
- `322.b`, `323.b`: clear `ENT_fork_agree_partition` and `fork_halifax_partition_in_force`.
- `325`: turn `ENT`'s agreement flag into a global flag, as KR does for its four demands.
- `326`, `328`: clear the new flags.
- `330.a`, `332.a`: clear `ENT_fork_agree_partition` and `fork_halifax_partition_in_force` along with KR's own Halifax flags.

## Files

- `events/zz_fork_long_war_peace_events.txt` (namespace `fork_peace`)
- `common/scripted_triggers/zz_fork_long_war_peace_triggers.txt`
- `common/scripted_effects/zz_fork_long_war_peace_effects.txt`
- `common/on_actions/zz_fork_long_war_peace_on_actions.txt`
- `common/ai_strategy/zz_fork_long_war_peace.txt`
- `localisation/replace/zz_fork_long_war_peace_l_english.yml`

## Known limits and untested assumptions

- Whether `force_capitulate` on the remaining Internationale members, right after Britain's white peace, opens a peace conference. Needs an in-game test.
- Whether pairwise `white_peace` between non-leading war participants removes them from the war as expected. KR itself does this in `faction_collapse_member_peace_effect`.
- When `GER` and `JAP` lead the two sides of one war, their direct `white_peace` may end that whole war, against the design. Since the 2026-12-04 revision this would wrongly end the wars of the former Co-Prosperity Sphere members. Needs an in-game test.
- `war_length_with` is checked from the Entente leader's scope (`ENT = { war_length_with = { tag = ENG … } }`), because the documentation does not say whether a tag alias works as its `tag` value.
- The Halifax partition runs only through KR's hand-back events, which fire only for German allies holding British or French land after the Union of Britain or the Commune is gone. If the Entente retakes Britain or France itself, nothing is partitioned.
- Since 2026-12-04 the Japan request to the Entente goes out only after Germany accepts, and only once.
