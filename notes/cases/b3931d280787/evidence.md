# Detective evidence for `0xb3931d2807874200388a0bb9055a4c3ca9899229d3deb53edf27e8943367c2c0`

## Request

The request is `FROZEN`. It concerns Safe `0xd08edab229756aa26fc6ba458cc4feb64e8ff549` on Arbitrum One (chain ID 42161) and nonce 21. Gnosis Chain proposal transaction `0xc4c899d65fff0a4f5d9d1366398bd0300b5a990fb5aadc47bae841bf2e6e19c4` was recorded at block 49826948, `2026-12-17T00:24:20Z`.

The evidence cutoff is Arbitrum block 533996923, `2026-12-17T00:24:19Z`. Ethereum block 26646451 identifies the verified Charter `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`. The disputed rule is R-4.6. Followed the proposal-status and target-risk playbooks.

## Proposal status

No separate status artifact was available for this evidence report.

## Transaction

The proposal calls `0xed127ec2569fa7a1d7e4708898061c9c41f5ed27` using `CALL` with 0 wei.

## Leads

- `0xc84a0928632382e75c543acced101b9525027362` voted `APPROVED` with reason ``.
- `0x6d081448c04d9ef7cf8ecf54207b1931ecc25312` voted `DENIED` with reason `R-4.6`.

Denial reasons identify the disputed rules. They are excluded as evidence about target risk.

## Evidence

| ID | Fact | Rules | Source | Cutoff |
| --- | --- | --- | --- | --- |
| F1 | The proposal contains no protocol-recorded purpose. The value of oracleData is `0x`. | R-4.6, § 2.11 | onchain, `request.json proposal.oracleData` | Arbitrum 533996923, `2026-12-17T00:24:19Z` |
| F2 | The Safe `0xd08edab229756aa26fc6ba458cc4feb64e8ff549` uses proxy `1.4.1` and singleton `1.4.1+L2`. | R-4.6, § 2.8 | onchain, `arbot calls -abi -json -request-file request.json` | Arbitrum 533996923, `2026-12-17T00:24:19Z` |
| F3 | Arbot lists call 1, a root `CALL` to `0xed127ec2569fa7a1d7e4708898061c9c41f5ed27` with 0 wei. Code size is 9373 bytes and code hash is `0x21f31e1d25acf6ba4d154adea09922d9f8d3562971cfa315c782402d714f0e98`. Arbot did not identify a built-in function. | R-4.6, § 2.8 | onchain, `arbot calls -abi -json -request-file request.json` | Arbitrum 533996923, `2026-12-17T00:24:19Z` |
| F4 | Sourcify lookup for `0xed127ec2569fa7a1d7e4708898061c9c41f5ed27` returned `unverified`. It supplied no function decode for this call. | R-4.6, § 2.6, § 3.4 | offchain, `arbot calls -abi -json -request-file request.json`. Observed `2026-12-18T07:36:51Z`. Arbot reports the lookup against the code of the directly called account at the proposal snapshot. Source coverage alone does not establish the target's risk. <https://sourcify.dev/server/v2/contract/42161/0xed127EC2569FA7A1D7e4708898061C9C41F5eD27?fields=compilation.fullyQualifiedName,compilation.compilerVersion,runtimeBytecode.onchainBytecode,abi> | Arbitrum 533996923, `2026-12-17T00:24:19Z` |
| F5 | Arbot reports account `0xed127ec2569fa7a1d7e4708898061c9c41f5ed27` with nonce 1, native balance 0 wei, and code size 9373 bytes. | R-4.6, § 2.8 | onchain, `arbot account -json -request-file request.json 0xed127ec2569fa7a1d7e4708898061c9c41f5ed27` | Arbitrum 533996923, `2026-12-17T00:24:19Z` |
| F6 | The Safe's indexed nonce history contains 21 decoded execution entries at or before this request's cutoff. The later b167 snapshot was queried once and execution blocks strictly filtered to this request's cutoff. | R-4.6, § 2.8 | offchain, `arbot executions -all -calls -json -request-file .msgboard/b167373ccbe5/request.json`. Observed `2026-12-18T07:38:49Z`. Arbot validates service results using the Safe's onchain events and reconstructed transaction hashes. Module executions are outside this index. <https://api.safe.global/tx-service/arb1> | Arbitrum 533996923, `2026-12-17T00:24:19Z` |
| F7 | The bounded set has no successful prior decoded listed call to this request's direct target. This comparison does not cover nested calls or module transactions. | R-4.6, § 2.8 | derived, `arbot executions -all -calls -json -request-file .msgboard/b167373ccbe5/request.json` | Arbitrum 533996923, `2026-12-17T00:24:19Z` |

## Gaps

- **G1 (decisive)** Public security flags for known target accounts and address arguments `0xed127ec2569fa7a1d7e4708898061c9c41f5ed27`, and for any nested targets not yet identifiable. No trusted provider is integrated. The presence or absence of a reliable warning has not been established.
- **G2 (decisive)** Verified behavior, access-control context and complete nested target or created-contract inventory at the request snapshot. The top-level target and ABI lookup do not establish effects or resolve all delegated or nested calls. Any created runtime bytecode requires separate evidence.
- **G3 (additional limitation)** Complete prior Safe interactions with the targets and independently confirmed deployment provenance and age. The nonce history was reported complete, but module transactions remain outside it. No separate verified creator or deployment provenance was obtained.

## Conflicts

None observed.

## Excluded

Later transaction effects and unsupported risk labels are excluded from the evidence.
