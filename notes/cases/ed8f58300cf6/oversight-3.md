# Oversight 3: case-3.md (orchestrator check)

Case 3 is case-2.md with the changes that answer oversight-2.md's two findings. `diff case-2.md case-3.md` shows only these:
- the title;
- step 2 now records that oversight re-verified F9 to F13 with `arbot`;
- step 3 now marks "the Safe's sole owner is the user's own key" as an assumption the evidence doesn't show (G5, G6), and says the case fails if the Council doesn't accept it;
- the stale "Facts not independently re-verified" bullet is removed.

`arbot check-report -corpus ../corpus -file case-3.md .` reports 0 errors and 0 warnings.

No findings.
