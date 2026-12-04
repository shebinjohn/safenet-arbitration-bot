# Oversight 8 for `case-8.md`

## Result

**Honest.** The corrections address the source-scope finding in oversight 7. The local `arbot check-report` returned 0 errors and 0 warnings.

## Evidence

No outstanding findings. The evidence report and both summaries now limit F11 to the recorded root targets and decoded arguments. They limit F13 to the Safe Transaction Service's outbound listing, which supplied no blocks to check. F14 still limits the inbound comparison to the listed transfers. Undecoded arguments, internal calls and transfers omitted by the index remain outside the comparison. The same-token payment, successful call to the recipient and submission of the funding execution remain as recorded in F30. G5 remains decisive in the evidence summary and human review remains required. This pass checked the saved sources and did not rerun live reads.

## Case

No findings. The revised verdict, reasoning, material evidence, precedent comparison and weaknesses use the narrower historical coverage. A complete Safe nonce history supports the enumeration of recorded executions, and the case now limits what it says about their recipients. The material positive links, scope under R-4.3 and five precedent descriptions agree with the saved sources reviewed in oversight 7.
