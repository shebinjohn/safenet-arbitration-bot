# Evidence summary

## Facts

| ID | Fact | Rules | Source | Cutoff |
| --- | --- | --- | --- | --- |
| F1 | The proposal contains no protocol-recorded purpose. The oracleData is `0x`. | R-4.3, § 2.4, § 2.11 | onchain, `request.json proposal.oracleData` | Arbitrum 533335721, `2026-12-14T20:36:49Z` |
| F2 | The Safe `0x49fa954b6c2cd14b4b3604ef1cc17ced20a9e42c` delegate-calls MultiSendCallOnly 1.5.0 at `0xa83c336b20401af773b6219ba5027174338d1836`. Arbot lists two batched CALLs with zero native value. | R-4.3, § 2.3, § 2.4 | onchain, `arbot calls -abi -json -request-file request.json` | Arbitrum 533335721, `2026-12-14T20:36:49Z` |
| F3 | The first batched call goes to token contract `0xe6c8d111337d0052b9d88bf5d7d55b7f8385acd3` and decodes to `approve(address,uint256)`, approving spender `0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae` for 160611476405730448 token base units. This identifies the permission target, not a transfer recipient. | R-4.3, § 2.4 | onchain, `arbot calls -abi -json -request-file request.json` | Arbitrum 533335721, `2026-12-14T20:36:49Z` |
| F4 | The second batched call goes to `0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae` with zero native value, and has no decoded function. Neither listed call is a direct decoded token transfer. | R-4.3, § 2.4 | onchain, `arbot calls -abi -json -request-file request.json` | Arbitrum 533335721, `2026-12-14T20:36:49Z` |
| F5 | Sourcify returned a verified ABI for the directly called account `0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae` but arbot still reports both function fields as null. | R-4.3, § 2.4 | offchain, `arbot calls -abi -json -request-file request.json`; observed `2026-12-15T08:37:14Z`. Arbot matched the verified runtime bytecode to the directly called account at the Safe snapshot. This verifies that account's ABI without establishing the facet or decoding the receiver arguments. <https://sourcify.dev/server/v2/contract/42161/0x1231DEB6f5749EF6cE6943a275A1D3E7486F4EaE?fields=compilation.fullyQualifiedName,compilation.compilerVersion,runtimeBytecode.onchainBytecode,abi> | Arbitrum 533335721, `2026-12-14T20:36:49Z` |
| F6 | The whole-batch snapshot simulation reports `success` using `simulateAndRevert`. That result does not include a decoded value transfer pathway. | R-4.3, § 2.4 | onchain, `arbot simulate -json -all -trace -request-file request.json` | Arbitrum 533335721, `2026-12-14T20:36:49Z` |

## Gaps

- **G1 (decisive)** Whether the second call sends value, to whom, and in what amount, including the ultimate receiver fields of the bridge call. The verified ABI for the called account does not decode this function. Arbot does not resolve and apply the diamond facet ABI and decode nested tuple receiver fields. The approval spender is not proof of any transfer destination.
- **G2 (additional limitation)** Nested snapshot call trace and decoded value movements. Blast did not supply a trace at this snapshot: debug_traceCall: HTTP 401 Unauthorized: Only core evm requests are allowed. A trace of nested calls alone may not decode tuple receivers or show emitted ERC-20 transfer logs. Available command: `arbot simulate -json -all -trace -request-file request.json`.
- **G3 (additional limitation)** Token metadata and actual recipients’ account properties, history and prior links to the Safe. Recipient-specific history and comparisons cannot be scoped before identifying the actual recipients. This run did not rely on token metadata, only the token contract address and base-unit approval amount. No Etherscan key was configured for this evidence run. Arbot’s history does not fully cover outgoing native value, ERC-721 transfers, pre-deployment native receipts, or module transactions.
- **G4 (additional limitation)** Standard user behavior for truly comparable payments and public flags or labels for the actual recipients. This run established neither the actual recipients nor a valid comparison set. Arbot does not provide recipient labels or flags.

## Conflicts

None observed.

## Uncertainty

High. The actual recipient and value flows could decide R-4.3. The decoded calls identify the approval spender and the directly called account, while the second call's effects and ultimate recipients remain unresolved.

## Suggested ruling

A suggestion for the prosecutor and the judge, not a verdict.

The evidence establishes the two calls and their call targets. It does not establish the actual value recipients, so it supplies no supported security suggestion for R-4.3.

## Human review

Required.

- G1 is decisive and open. Resolve the receiver fields with the verified facet at this request’s Arbitrum snapshot, then compare each actual receipt of value with the Safe’s established pattern.
