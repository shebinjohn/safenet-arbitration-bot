# Detective evidence for `0xa0e12a280c6752745dbcb684d35386332bc73ca9dce38f1c2b7039dee94ed5db`

## Request

The request is `FROZEN`. It concerns Safe `0xd08edab229756aa26fc6ba458cc4feb64e8ff549` on Arbitrum One (chain ID 42161) and nonce 22. Gnosis Chain proposal transaction `0x2e0fc44899dbd613ce6f555c50782fb9caf82be57fc0582bbf2516a6fe9ac225` was recorded at block 49827267, `2026-12-17T00:51:20Z`.

The evidence cutoff is Arbitrum block 534002783, `2026-12-17T00:51:19Z`. Ethereum block 26646586 identifies the verified Charter `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`. The disputed rule is R-4.6. Followed the proposal-status and target-risk playbooks.

## Proposal status

No separate status artifact was available for this evidence report.

## Transaction

The proposal calls `0xc46b4a09de7471c8242bb72aa2da43b86ba65b74` using `CALL` with 0 wei.

## Leads

- `0xc84a0928632382e75c543acced101b9525027362` voted `APPROVED` with reason ``.
- `0x6d081448c04d9ef7cf8ecf54207b1931ecc25312` voted `DENIED` with reason `R-4.6`.

Denial reasons identify the disputed rules. They are excluded as evidence about target risk.

## Evidence

| ID | Fact | Rules | Source | Cutoff |
| --- | --- | --- | --- | --- |
| F1 | The proposal contains no protocol-recorded purpose. The value of oracleData is `0x`. | R-4.6, § 2.11 | onchain, `request.json proposal.oracleData` | Arbitrum 534002783, `2026-12-17T00:51:19Z` |
| F2 | The Safe `0xd08edab229756aa26fc6ba458cc4feb64e8ff549` uses proxy `1.4.1` and singleton `1.4.1+L2`. | R-4.6, § 2.8 | onchain, `arbot calls -abi -json -request-file request.json` | Arbitrum 534002783, `2026-12-17T00:51:19Z` |
| F3 | Arbot lists call 1, a root `CALL` to `0xc46b4a09de7471c8242bb72aa2da43b86ba65b74` with 0 wei. Code size is 5247 bytes and code hash is `0xa9226e31d93aa84a17c55a4517211d281aaa550b768132bd6fe686cc112ff33f`. Arbot did not identify a built-in function. | R-4.6, § 2.8 | onchain, `arbot calls -abi -json -request-file request.json` | Arbitrum 534002783, `2026-12-17T00:51:19Z` |
| F4 | Sourcify lookup for `0xc46b4a09de7471c8242bb72aa2da43b86ba65b74` returned `unverified`. It supplied no function decode for this call. | R-4.6, § 2.6, § 3.4 | offchain, `arbot calls -abi -json -request-file request.json`. Observed `2026-12-18T07:37:24Z`. Arbot reports the lookup against the code of the directly called account at the proposal snapshot. Source coverage alone does not establish the target's risk. <https://sourcify.dev/server/v2/contract/42161/0xc46b4a09DE7471C8242bb72aA2da43B86bA65B74?fields=compilation.fullyQualifiedName,compilation.compilerVersion,runtimeBytecode.onchainBytecode,abi> | Arbitrum 534002783, `2026-12-17T00:51:19Z` |
| F5 | A separate Sourcify source lookup for `0xc46b4a09de7471c8242bb72aa2da43b86ba65b74` reported `unverified` and returned no verified source files. | R-4.6, § 2.8 | offchain, `arbot contract-source -json -request-file request.json 0xc46b4a09de7471c8242bb72aa2da43b86ba65b74`. Observed `2026-12-18T07:39:17Z`. This lookup was performed against the code at the request snapshot. It establishes missing verification from this provider only. <https://sourcify.dev/server/v2/contract/42161/0xc46b4a09DE7471C8242bb72aA2da43B86bA65B74?fields=compilation.fullyQualifiedName,compilation.compilerVersion,runtimeBytecode.onchainBytecode,sources> | Arbitrum 534002783, `2026-12-17T00:51:19Z` |
| F6 | The Safe's indexed nonce history contains 22 decoded execution entries at or before this request's cutoff. The later b167 snapshot was queried once and execution blocks strictly filtered to this request's cutoff. | R-4.6, § 2.8 | offchain, `arbot executions -all -calls -json -request-file .msgboard/b167373ccbe5/request.json`. Observed `2026-12-18T07:38:49Z`. Arbot validates service results using the Safe's onchain events and reconstructed transaction hashes. Module executions are outside this index. <https://api.safe.global/tx-service/arb1> | Arbitrum 534002783, `2026-12-17T00:51:19Z` |
| F7 | The bounded set has no successful prior decoded listed call to this request's direct target. This comparison does not cover nested calls or module transactions. | R-4.6, § 2.8 | derived, `arbot executions -all -calls -json -request-file .msgboard/b167373ccbe5/request.json` | Arbitrum 534002783, `2026-12-17T00:51:19Z` |

## Gaps

- **G1 (decisive)** Public security flags for known target accounts and address arguments `0xc46b4a09de7471c8242bb72aa2da43b86ba65b74`, and for any nested targets not yet identifiable. No trusted provider is integrated. The presence or absence of a reliable warning has not been established.
- **G2 (decisive)** Verified behavior, access-control context and complete nested target or created-contract inventory at the request snapshot. The top-level target and ABI lookup do not establish effects or resolve all delegated or nested calls. Any created runtime bytecode requires separate evidence.
- **G3 (additional limitation)** Complete prior Safe interactions with the targets and independently confirmed deployment provenance and age. The nonce history was reported complete, but module transactions remain outside it. No separate verified creator or deployment provenance was obtained.

## Conflicts

None observed.

## Excluded

Later transaction effects and unsupported risk labels are excluded from the evidence.
