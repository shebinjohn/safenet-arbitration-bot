# Oversight 6: case-6.md (orchestrator check)

Case 6 is case-5.md with the change that answers oversight-5.md's blocking finding. `diff case-5.md case-6.md` shows only:
- the title;
- line 39, reordered so that the `0x8b83aa12…` ruling sentence comes before the two Safe addresses. The facts are unchanged.

The stale G5 line in `evidence-summary.md` (oversight-5 finding 2) was corrected to "Decisive: yes". `arbot check-report -corpus ../corpus -file case-6.md .` reports 0 errors and 0 warnings.

No findings.
