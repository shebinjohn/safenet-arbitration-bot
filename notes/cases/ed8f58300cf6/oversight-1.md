# Oversight findings: case 1, request 0xed8f58300cf691ec1a5a21aa4ce3d877553d8cdc55fd90c1fc4355701f023399

## Result

problems found (minor, in the case; the evidence has no false fact, but part of it could not be verified)

## Evidence

No false fact found. Verified with `arbot`:

- `arbot account` for the USDC token: `safeBalance` 130396630000, decimals 6, so the transfer value 130396630000 (F2) equals the Safe's whole balance (F3, F4).
- `arbot safe -address 0x93f96d0775e3d915228bab5e91f5ef09262847aa -compare 0x3e4c3c772c1e1c576b7171b4b8e4093641914874`: the recipient is a Safe 1.3.0 proxy, singleton 1.3.0, owners 0x6fbdecf45442977e9b7d15f80613edb596400144, 0x7a7033d0b3177e4c71b5cae48247e4c3ba9b9cee, 0x92df32b7684173727c6b7e1a84da7875dc2ecdef, threshold 2, nonce 93, no modules, zero guard. The Safe is a 1.5.0 proxy with the single owner 0x1578ed833d986c1188d1a998aa5fecd418bef5da, threshold 1, nonce 8. `owners.shared` is empty (F5, F7, F8).
- `arbot transfers -in -blocks 5000`: block 26550249 (2026-12-03T14:35:59Z), transaction 0x7b4f2d331cd18cb0339e832b64ff9ab305bb2ce56c25fb7e1f1409c54b57c800, erc20 USDC 130396630000 from 0x3b4d794a66304f130a4db8f2551b0070dfcf5ca7 (F14). 26551277 - 26550249 = 1028 (F15).
- `arbot explorer creation`: creator 0x1578ed833d986c1188d1a998aa5fecd418bef5da, factory 0xa6b71e26c5e0845f74c812102ca7114b6a896ab2, txHash 0x8979fd7c0527cc9dd261b0f9ff692bac1b3a9bffe277eb0f50b2fcfdd3e1e12d, block 15266176, 2022-08-02T23:56:46Z, `confirmedOnchain` true with receipt, sender and codeAt true and codeBefore false (F16).
- `arbot explorer txs`: count 100, not capped, 78 `execTransaction` of which 77 are from 0x1578ed833d986c1188d1a998aa5fecd418bef5da and one from 0x37869046e2765dc8af4d60493115b814a57ae3a0, 21 from 0x290ca4da2c963dea5ae736469a5b8a53d64d4e6a, 1 from 0x2585c82691f77b9e8a55e707a68b79cb4e4b8549; first block 15328326, last of the owner's block 26198126; no transaction involves the Safe (F18).
- `arbot explorer tokentx`: count 130, not capped, none with the Safe; exactly five transfers involve the owner, with the values and times of F19 (USDC 154782985454 from the owner on 2026-07-30T01:48:47Z; WETH 90609952069799153152 to the owner on 2026-06-08T13:38:23Z). Owner look-alikes starting `0x157` and ending `f5da` are among the counterparties (F20). The prefix and suffix comparison of F21 recomputes as stated.

Could not verify:

- F9, F10, F11 (the Safe's 8 complete executions, none involving the recipient), F12 and F13. `arbot executions -all` and `arbot transfers -all` fail with `HTTP 429 Too Many Requests: {"error_msg":"Monthly quota exceeded"}` from the Safe Transaction Service. The log scan, `arbot executions -calls -blocks 150000` (and 20000), fails on the chainlist config with `eth_getLogs: JSON-RPC error 4444: pruned history unavailable`, and on the Etherscan config with `JSON-RPC error 15: You reached Public endpoint rate limit`, in five tries over several minutes. These are failures to get an answer, so the facts are unverified, not false. What did agree: the recent inflows (F14) and the Safe's nonce 8 at `safeBlock` (`arbot safe`), which fits 8 executions with nonces 0 to 7. That the recipient is absent from them is not independently verified.
- F22 and the status facts (section 2 of the report) were not rerun.

The evidence summary has the same facts and gaps as the report (22 facts, G1 to G7, none decisive, `humanReview` false with uncertainty `medium`). The sources of F9, F16 and F18 have the right kinds (`offchain`, with URL and observation time). I found no difference.

## Case

`arbot check-report -corpus .msgboard/corpus -file case-1.md .msgboard/ed8f58300cf6` reports 0 errors, 0 warnings, with the 10 rulings. All 10 cited rulings exist in the corpus with the outcomes the case gives (82c7a6da, 6814ad32, fdc0b5ed, e7f55a3d insecure; the other six secure), all R-4.3. Disputed rule and votes are as in the request. Findings, all on precedent descriptions:

1. Precedents section, 0x586a2ed7… and 0x3d837c9e…: "They also hold that a clear address-poisoning check supports, but does not alone decide, the set." The 0x3d837c9e… document says nothing about address poisoning. The 0x586a2ed7… document only says the recipient "shows no sign of address poisoning" among its reasons. The holding that it "does not alone decide" is from 0x82c7a6da… ("The absence of resemblance to the Safe's counterparties rules out address poisoning, but does not place the address inside the set"), not from these two.
2. Same bullet: "0x3d837c9e… follows that when no prior-payment link exists." The 0x3d837c9e… document has a prior-payment link (the recipient sent the Safe exactly 4000000000000000 wei, and the Safe's sole owner sent it to the recipient). It says who controls the recipient is "absence of evidence and not determinative", but it does not say that when no link exists.
3. Argument step 5: "in each of them the recipient had no link to the Safe or its owner." 0x6814ad32…, 0xfdc0b5ed… and 0xe7f55a3d… record no link to the Safe or its history ("unlinked", "no link to the Safe's history"); none says the recipient's links to the Safe's owner were checked. Their owners are named but not compared with the recipient. "Or its owner" is stronger than the rulings say.
4. Argument step 3, last paragraph: "Together they point to a single operator behind the owner and the recipient." This is an inference, not a fact in the report. The report (G5) says that who controls the recipient is a gap, and the Weaknesses section says the owner could be a relayer or general deployer. The case's own text is inconsistent on this: it should be marked as inference, not as a conclusion of the evidence.
5. Argument step 3 and Precedents: the case treats 0x82c7a6da… as requiring "address-specific evidence of the kind" that this case has. That ruling lists a prior transfer out of the Safe, a prior inflow of the same token in a higher quantity, ownership of the Safe, a recorded purpose, or public trusted documentation, none of which is present here. The case notes the list says "includes", but the claim that the evidence is "of the kind that [the ruling] requires" overstates it. Creation or submission by the Safe's owner is not on the ruling's list.

Weaknesses of facts that are sound: the case marks F18, F19 and F20 as Etherscan and not confirmed onchain, and reports observation times matching the report.
