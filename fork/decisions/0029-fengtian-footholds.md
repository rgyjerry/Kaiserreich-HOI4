# 0029 — German footholds in Fengtian during a multi-sided war

Decision 0006 previously inferred partial occupation from the allegiance of every enemy of the state owner. An independent Chinese front could therefore hide a German foothold.

Use the country trigger `controls_province` for contested states. The country must be Germany or its ally, and the province must belong to the state being evaluated. The state controller shortcut and the checks on its owner still apply. An independent advance alone cannot qualify. The weekly schedule, event choices, terms and cooldown follow decision 0006.

After a map update, compare both the state list and the province groups in `common/scripted_triggers/zz_fork_long_war_peace_triggers.txt` with the opening owners and province lists in `history/states`.
