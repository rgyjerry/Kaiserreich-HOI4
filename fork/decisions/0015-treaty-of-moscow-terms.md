# 0015 — Treaty of Moscow: Ukraine gets only Rostov, Central Asia is restored, the North Caucasus and the Far East become independent

**Status:** accepted and implemented on branch `treaty-of-moscow-terms` (2026-12-04). Not tested in game.

## Context

When Germany defeats Russia, `russia_foreign_policy_events.1302` ("The Treaty of Moscow") calls `RUS_set_up_peace_conference_with_germany` (`common/scripted_effects/RUS effects (Russia).txt`) and opens a peace conference. In KR 1.7.2 that effect:

- flags for the conference every Russian state that is outside the regional annexation hubs (Karelia, Moscow, Ekaterinodar, Tuva, Novosibirsk, Petropavlovsk, Vladivostok, Bukhara, Tashkent, South Sakhalin, Alash-Kala, Khorezm, and Dagestan unless Germany completed "The Clash of Civilisations" or "Siegfrieden"), or that an enemy at war cores, claims or holds in its ambition area;
- flags all of Central Asia, including Russia's Central Asian subjects, when Russia is at war with a Central Asian country, Persia, Afghanistan, the Raj or a few others, or when an enemy holds land next to Karakum; otherwise releases Kazakhstan, Turkestan, Bukhara and Khiva on the land Russia controls, if their capital is Russian and unflagged;
- gives every other Russian state to the new Russia (`RSA`), then sends back to the conference every `RSA` state claimed by, or in the ambition area of, the Baltic, Belarus, Lithuania or Ukraine, whether or not they are at war. Ukraine's ambition area includes Rostov, Ekaterinodar and Novorossiysk, so with the default start all three always reach the conference;
- if `RSA` already existed (the Free Russian Army), lets the Far Eastern Army (`FER`) be annexed into it later (`russia_free_army_events.20`).

The user asked for four changes, and chose the names and the North Caucasus extent from maps drawn for this decision:

1. Ukraine may gain only Rostov.
2. Central Asia never goes to the conference. If Russia annexed Kazakhstan, Turkestan, Bukhara or Khiva, or any of their land, that land goes straight back to them.
3. The four Mountain Republic states and the five states north of them (Ekaterinodar, Novorossiysk, Stavropol, Elista, Velikoknyazhesk) become one independent country whose independence Germany guarantees, in every case (no focus condition). KR has no country for those five states; in Russia's federal system they are the Kuban, Don and Astrakhan Cossack Hosts (and Stavropol). The country uses the Mountain Republic's tag `MNR` under a new name.
4. The Far East around Vladivostok becomes independent, and Russia may never again attack or annex it. The area is the core area of the Far Eastern Army's revolt (`FER_setup_far_eastern_army`, regions Primorye and Amur): Vladivostok, Khabarovsk, Nikolayevsk, Amur and Blagoveshchensk. It uses the tag `FER`.

## Decision

- New effect `fork_tom_release_states` (`common/scripted_effects/zz_fork_treaty_of_moscow_effects.txt`), called in Russia's scope right after the effect annexes a subject Mountain Republic and before any state is flagged:
  - the nine North Caucasus states Russia owns get an `MNR` core and go to `MNR` with KR's `transfer_state_during_war` (occupied provinces stay with an occupier at war with `MNR`). `MNR` gets the cosmetic `MNR_fork_ciscaucasia`, Germany (`ROOT`) guarantees it, and Germany keeps the oil rights in Chechnya and Dagestan that the treaty gave it from `RSA` before;
  - every Russian-owned core state of `KAZ`, `TRK`, `BUK` or `KHI` goes to that country, whether it exists or not;
  - the five Far East states Russia owns get an `FER` core and go to `FER`. `FER` gets the cosmetic `FER_fork_amur_ussuri` and makes white peace with Russia if they are at war; the global flag `fork_tom_far_east_protected` is set.
  Because these states leave Russia first, they reach neither the conference nor `RSA`. Ekaterinodar and Novorossiysk going to the North Caucasus leaves Rostov as the only Ukrainian gain.
- The Central Asia block that sends all of Central Asia to the conference gets `always = no` in its limit.
- New effect `fork_tom_protect_far_east`, called just before the treaty's news event: every existing country with original tag `RSA` or `RUS` makes white peace with `FER` if at war and signs a non-aggression pact with it.
- `common/ai_strategy/zz_fork_treaty_of_moscow.txt`: `declare_war` −10000 against `FER` for AI countries with original tag `RSA` or `RUS` while `fork_tom_far_east_protected` is set.
- KR's routes for Russia to take the Far East back are closed while the flag is set: the focus "Siberian Ultimatum" (`RUS_siberian_ultimatum`) is bypassed; "Ultimatum from Boldyrev" (`russia_free_army_events.24`), "From Siberia with Scorn" (`.19`, the war declaration) and "Unification with Siberia" (`.20`, the annexation) do not fire.
- Names (user's choice from three candidates each), in `localisation/replace/zz_fork_country_names_l_english.yml` and `fork/data/country_names.tsv`:
  - `MNR_fork_ciscaucasia`: "Ciscaucasian Federation", adjective "Ciscaucasian". Ciscaucasia is the land north of the Caucasus range; "Federation" follows the Cossack Hosts' and OSKAB's autonomy in KR's Russia.
  - `FER_fork_amur_ussuri`: "Amur-Ussuri Republic", adjective "Amurian", after the two rivers and the Amur and Ussuri Cossack Hosts.
  - Every ideology uses the same name; the user chose one name and no variants.
  Rejected: "Union of the Caucasian Hosts and Mountain Peoples", "Elbrus Confederation"; "Free State of Primorye", "Amur Host State". German East Asia keeps its name (decision 0004), at the user's request.
- Flags: copies of `MNR.tga` and its three socialist variants, and of `FER.tga`, in all three sizes, as in decision 0005. These cosmetics replace KR's own `FER` cosmetic (`FER_army` and the others) on purpose; naming rule 10 is about name fixes and does not apply.

## Upstream edits

Every added line ends with `# fork 0015`:
- `common/scripted_effects/RUS effects (Russia).txt`: three lines in `RUS_set_up_peace_conference_with_germany` (the two effect calls and `always = no`). A scripted effect cannot be overridden from another file.
- `common/national_focus/RUS focus (Russia).txt`: the bypass of `RUS_siberian_ultimatum` (three lines).
- `events/RSA events (Free Russian Army).txt`: one trigger line each in `.20` and `.24`, and a new three-line trigger block in `.19`.

## Known limits

- The non-aggression pact, the AI strategy and the closed events stop the AI and KR's scripted routes. A player Russia could still break the pact.
- The released countries start from their own history files (KR's `MNR` and `FER` leaders and parties, few technologies); no technology is transferred.
- If the Far Eastern Army already exists at the treaty, it keeps everything it owns, including Siberian land beyond the five states, and is still renamed.
- If the Mountain Republic exists at the treaty as an independent ally of Russia at war with Germany, the guarantee is given while they are at war.
- In a save where the treaty has already happened, nothing changes.
- Not tested in game.
