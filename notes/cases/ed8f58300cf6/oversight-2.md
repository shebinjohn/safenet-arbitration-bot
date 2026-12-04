# Oversight findings: case 2, request 0xed8f58300cf691ec1a5a21aa4ce3d877553d8cdc55fd90c1fc4355701f023399

## Result

problems found (minor, both in the case; the evidence has no false fact, and F9 to F13 are now verified)

## Evidence

No false fact. F9 to F13 re-verified this time with `-config .msgboard/config-chainlist.json`; the Safe Transaction Service answered (one other call returned `HTTP 429 ... Monthly quota exceeded`, and worked on retry):

- `arbot executions -all -calls -abi`: "Nonce at block 26551277: 8 (complete)", "Missing nonces: none", 8 executions, nonces 0 to 7, source `service`, confirmed by the Safe's logs. Recipients (`to`) are 0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2 (withdraw), 0x3B4D794a66304F130a4Db8F2551B0070dfCf5ca7 (nonce 1, value 2000000000100000000000), 0x183ef7195d443a3dA7EC1d7003BaCa1ff490757D (nonces 2 to 5), 0xCCaE58287955fB468f8a7c8b345A976Cf6e12E6E (nonces 6, 7). Created in block 26406461 (2026-11-13T13:52:35Z). Matches F9, F10, F12.
- `arbot executions -all -calls -json`: the recipient `0x93f96d0775e3d915228bab5e91f5ef09262847aa` occurs nowhere in the output (to, data, decoded arguments): F11 holds as stated, none is an ERC-20 transfer decoded.
- `arbot transfers -all -json`: `"transfers": []`, service listed 0, blocks 0, unmatched 0, as F13 says.

Evidence summary: not re-diffed beyond oversight 1 (no change since). No findings.

## Case

`arbot check-report -corpus .msgboard/corpus -file case-2.md .msgboard/ed8f58300cf6`: 0 errors, 0 warnings, 10 rulings.

oversight-1 findings: 1 (poisoning holding attributed to 586a2ed7/3d837c9e) fixed, the case now says the former only notes no sign of poisoning and the latter does not discuss it; the "clear check supports but does not decide" is now attributed to 0x82c7a6da…, correctly. 2 (3d837c9e "no prior-payment link") fixed, now says it had a link. 3 ("no link to ... its owner") fixed, now "record no link to the Safe or its history" and no owner check. 4 (single operator conclusion) fixed, marked as inference with G5. 5 (82c7a6da "of the kind") fixed, the case now says the list does not include it and calls it an extension.

Changed precedent descriptions checked against the full corpus files: 82c7a6da, 298149bb, 8b83aa12 (59536639375 USDT in five transfers, shared owners no weight), 586a2ed7 (1,665,960 USDC.e, 1.3.0 proxy code hash, "shows no sign of address poisoning"), 3d837c9e (4000000000000000 wei, 1.5.0 proxy code, sole owner's transaction), 0a3fa617, ad61d659, 6814ad32, fdc0b5ed, e7f55a3d (whole EIGEN balance, over ten times the largest earlier payment, "no link to the Safe's history"). All accurate. Outcomes as given.

New findings:

1. Weaknesses, "Facts not independently re-verified": "Oversight could not re-verify F9 to F13 ... blocked, because the Safe Transaction Service quota was exceeded and the log scans failed." This is now false: oversight-2 re-verified F9 to F13 with `arbot executions -all -calls -abi` and `arbot transfers -all`. Remove or replace the bullet (the sentence about the case changing if a fact were wrong can go too).
2. Argument step 3, "How this relates to 0x82c7a6da…": "the Safe's sole owner is the user's own key (threshold 1)". Not in the report. Threshold 1 shows the owner can sign alone, not that it is the user's key, and the case's own Weaknesses say the owner's code (size 23) is unidentified (F17, G6) and it may be a relayer or deployer. Mark it as an assumption or drop it.
