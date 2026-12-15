# Detective evidence for `0x85117b365b56fb02a5925efa58ec3ec071937b72c98e2979e75fbca84b1e5900`

## Request

The request is `FROZEN`. It concerns Safe `0x49fa954b6c2cd14b4b3604ef1cc17ced20a9e42c` on Arbitrum One (chain ID 42161) and nonce 5. Gnosis Chain proposal transaction `0x2155f980d8e85536eabed7108d66250d688969219719c1f99d2103bdbee26da8` was recorded at block 49790311, `2026-12-14T20:36:50Z`.

The evidence cutoff is Arbitrum block 533335721, `2026-12-14T20:36:49Z`. Ethereum block 26630953 identifies the verified Charter `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`. The sole disputed rule is R-4.3. Followed the proposal-status and value-recipient playbooks.

## Proposal status

See the separately collected status report. Effects of any post-proposal execution are not evidence (§ 3.6).

## Transaction

The Safe `0x49fa954b6c2cd14b4b3604ef1cc17ced20a9e42c` delegate-calls MultiSendCallOnly 1.5.0 at `0xa83c336b20401af773b6219ba5027174338d1836`. Arbot lists two batched CALLs with zero native value.

The first batched call goes to token contract `0xe6c8d111337d0052b9d88bf5d7d55b7f8385acd3` and decodes to `approve(address,uint256)`, approving spender `0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae` for 160611476405730448 token base units. This identifies the permission target, not a transfer recipient.

The second batched call goes to `0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae` with zero native value, and has no decoded function. Neither listed call is a direct decoded token transfer.

## Leads

- `0xc84a0928632382e75c543acced101b9525027362`: `APPROVED`, reason ``.
- `0x6d081448c04d9ef7cf8ecf54207b1931ecc25312`: `DENIED`, reason `R-4.3`.

The votes establish the disputed rule. They supply no evidence about the value recipients.

## Evidence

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

The recipient-specific settings, transfer, and history checks cannot identify the as-yet unknown receiver.

## Conflicts

None observed.

## Excluded

The other same-nonce proposal and any subsequent real execution are kept separate from evidence of this request's effects at its cutoff. No later transaction effects are used here.
