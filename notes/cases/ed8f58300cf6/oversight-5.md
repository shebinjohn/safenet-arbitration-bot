# Oversight of case 5: request 0xed8f58300cf691ec1a5a21aa4ce3d877553d8cdc55fd90c1fc4355701f023399

## Result

problems found (2 findings, 1 blocking)

## Evidence

- All seven oversight-4 findings are fixed in case-5.md: (1) the funding amounts are now Etherscan's, with `arbot events` confirming only sender, target, success and block; (2) "chose" is gone, and F28 is an owner-list overlap; (3) the module of `0x25854e2a…` and threshold 1 of `0x288c0f49…` are stated; (4) `0x3d837c9e…` is described as the recipient's payment to the Safe, with no creation or ownership link; (5) `0x6814ad32…` and `0xfdc0b5ed…` are separated; (6) the sender is `0x290ca4da…4e6a`; (7) G5 is decisive and G6 not, matching evidence-summary.json (`humanReview` true, 2 reasons) and evidence.md (G5, G6, F28, F29, F30).
- Every changed statement in `diff case-4.md case-5.md` matches evidence.md as corrected (F26, F28 modules and thresholds, F29 balances and nonces, F30 a to d). The precedent descriptions of 0x3d837c9e… (1.5.0 proxy code, the only transfer into the Safe, no creation or ownership link), 0xfdc0b5ed… (nonce-0 Safe, entire USDC, just received from a third-party Safe, Safe 1.4.1 proxy, "at best evenly balanced") and 0x6814ad32… (the quote) match their corpus files in `.msgboard/corpus/`.
- `arbot check-report -corpus .msgboard/corpus -file case-5.md .msgboard/ed8f58300cf6`: 2 errors, 0 warnings, both at line 39.

## Findings

1. **Line 39 (blocking): `check-report` errors `precedent 0x25854e2a…` and `precedent 0x288c0f49…`.** In the bullet "Shares Safes with all three of the recipient's owners", the abbreviations `0x25854e2a…` (module sentence) and `0x288c0f49…` (threshold 1 sentence) sit before the outcome parenthesis `(secure)` of 0x8b83aa12…, in the same span after the previous parenthesis, so the tool reads them as precedent IDs. They are Safe addresses (F28). Fix: reword so no address abbreviation sits between a precedent's outcome parenthesis and the parenthesis before it. For example, put the sentence with the ruling and `(secure)` first, with the two abbreviated addresses before no outcome parenthesis in a later sentence, or refer to them as "the first Safe" and "the second Safe" (full addresses are already given earlier in the bullet), or write them in full. Rerun `arbot check-report` for 0 errors.
2. **Minor, in the evidence, not the case: `evidence-summary.md` line 47 says for G5 "Decisive: no. Decisive: if the owner's key signs for others...".** evidence-summary.json and evidence.md have G5 `decisive: true`, and the summary's "Human review: required" is consistent with that. The detective should fix the stale "Decisive: no." in the Markdown, so that the case's statement that the summary marks G5 decisive holds in both files.

No other findings.
