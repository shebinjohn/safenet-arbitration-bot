# Evidence summary

## Facts

| ID | Fact | Rules | Source | Block and time |
| --- | --- | --- | --- | --- |
| F1 | The proposal contains no protocol-recorded purpose; its oracleData is `0x`. | R-4.3, § 2.4, § 2.11 | onchain, `request.json proposal.oracleData` | 26554635 at `2026-12-04T05:14:47Z` |
| F2 | Safe `0x39a3c202dd07bd3285e7deed94446cf680576b49` has proxy and singleton version 1.4.1. Its transaction delegate-calls MultiSendCallOnly 1.4.1 at `0x9641d764fc13c8b624c04430c7356c1c7c8102e2`. Arbot expands two batched CALLs with zero native value. | R-4.3, § 2.3, § 2.4 | onchain, `arbot calls -abi -json -request-file request.json` | 26554635 at `2026-12-04T05:14:47Z` |
| F3 | The first batched call goes to `0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48` and decodes to `approve(address,uint256)`, granting spender `0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae` an allowance amount of 1000000000 token base units. | R-4.3, § 2.3, § 2.4 | onchain, `arbot calls -abi -json -request-file request.json` | 26554635 at `2026-12-04T05:14:47Z` |
| F4 | The second batched call is to `0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae` with zero native value and arbitrary calldata. Neither of the two listed calls is a direct decoded token transfer. | R-4.3, § 2.3, § 2.4 | onchain, `arbot calls -abi -json -request-file request.json` | 26554635 at `2026-12-04T05:14:47Z` |
| F5 | Sourcify returns a verified ABI for the directly called account `0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae`, and arbot reports both function and ABI function as null for the second call. | R-4.3, § 2.4 | offchain, `arbot calls -abi -json -request-file request.json`, 2026-12-04T14:56:07Z; Arbot matched the verified bytecode to the directly called account at safeBlock. This establishes the match for that account's ABI, not for a delegated facet or its inputs. <https://sourcify.dev/server/v2/contract/1/0x1231DEB6f5749EF6cE6943a275A1D3E7486F4EaE?fields=compilation.fullyQualifiedName,compilation.compilerVersion,runtimeBytecode.onchainBytecode,abi> | 26554635 at `2026-12-04T05:14:47Z` |
| F6 | Token `0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48` reports name `USD Coin`, symbol `USDC`, and 6 decimals. Arbot reports the Safe balance at that contract as 3230616964900 base units. | R-4.3, § 2.4 | onchain, `arbot account -json -request-file request.json 0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48` | 26554635 at `2026-12-04T05:14:47Z` |

## Gaps

- **G1 (Decisive)** The actual value recipients and amounts of the second call, including any bridge receiver, LayerSwap depository receiver and fee recipients encoded within tuples. The ABI matched to the directly called account does not decode the second call. Arbot does not resolve and apply a diamond facet ABI to this call or decode its nested tuple receiver arguments. A batch target or approval spender does not establish who receives value.
- **G2 (Decisive)** The nested execution path and token movements of the full batch using the request's pre-proposal Safe state. The initial trace attempt received HTTP 429 at eth_getStorageAt and the retry received HTTP 429 at eth_chainId. Neither produced trace evidence. A separate contract-source attempt also failed at eth_chainId with HTTP 429. Even a successful arbot call trace does not decode every nested receiver argument or list simulated token transfer logs. Available command: `arbot simulate -json -all -trace -request-file request.json`.
- **G3 (Additional limitation)** The actual recipients' account properties, prior transfers, history with the Safe and other accounts, and the comparable prior transaction pattern. The recipient addresses are unresolved (G1), so recipient-specific account and history checks cannot be scoped. No Etherscan key was configured for this evidence run. Arbot transfer coverage omits outgoing native and ERC-721 transfers, pre-deployment native receipts, and activity the transaction service does not index, including potentially module executions. Available command: `arbot executions -all -calls -json -request-file request.json`.
- **G4 (Additional limitation)** Standard user behavior for a comparable transaction and public labels or flags about actual recipients. The evidence run did not identify the underlying recipients or establish a comparison set. Arbot does not provide recipient labels or flags.

## Conflicts

None observed.

## Uncertainty

High. The identity of the ultimate value recipient can decide R-4.3. The decoded batch does not establish it, and the snapshot trace attempts failed.

## Suggested ruling

A suggestion for the `prosecutor` and the `judge`, not a verdict.

No suggestion. One decoded approval and one undecoded call do not establish who receives value. The later execution is outside the evidence cutoff.

## Human review

Required.

- G1 is decisive and open. Resolve the value-recipient fields with a verified facet ABI and admissible snapshot evidence before weighing the expected target set.
- G2 remains open. Retry the snapshot simulation on a node that can serve the trace and obtain decoded transfer evidence independently of the later execution.
