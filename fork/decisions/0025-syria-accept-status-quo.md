# 0025 — Syria accepts the status quo after hostilities begin

Use the opt-in global flag `fork_syria_accept_status_quo_pending` for an isolated Syrian–Ottoman war started with the `take_core_state` goal from `turkey_events.76.a`. Check that the two countries hold their pre-war ownership and the conflict has no other participants before enabling it.

On Syria's daily tick, request bilateral white peace so the engine resolves occupations and active fighting. Once the war has ended, consume the flag, remove the matching goal and apply the `add_war_support = -0.1` effect of option b. The original event fires once and keeps its normal AI weights. Earlier casualties and other wartime changes persist.

In-game check pending. Verify peace, return of occupied provinces to their owners and a single log entry across subsequent ticks and a reload. Wartime modifiers can affect displayed war support independently of the event penalty.
