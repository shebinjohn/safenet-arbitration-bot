# Detective evidence for `0xf5e0bd57bd690beb1f5a42bca39274d61dd7967c96adebbf476f59b81040d6ac`

## Request

The request remains `FROZEN`. Safe `0x39a3c202dd07bd3285e7deed94446cf680576b49` is on Ethereum Mainnet (chain ID 1). It was proposed at `2026-12-04T05:14:50Z` in Gnosis Chain block 49609647, transaction `0x5fe39f6978c0d4d32d3005aac330cc78fbc675468c4639cffec4ae1bd637ffa0`.

Evidence is as of `safeBlock` 26554635 at `2026-12-04T05:14:47Z` and `ethereumBlock` 26554635 at `2026-12-04T05:14:47Z`. Charter `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre` was verified. `R-4.3` is the sole disputed rule. Followed proposal-status and value-recipient.

## Proposal status

The saved status records Safe nonce 2 at the snapshot as unstale. The Safe later executed the proposal in block 26554644 at `2026-12-04T05:16:35Z`, transaction `0x48e76b6fa1580bf443365a766f79c48eacc6262bd4c814881979fdee09a3eb43`, with timing `after-freeze`. The recorded queue scan returned no proposals. The status noted a Safe Transaction Service HTTP 429 and used chain logs for execution. This describes status only (§ 3.6).

## Transaction

The request specifies a `DELEGATECALL` to `0x9641d764fc13c8b624c04430c7356c1c7c8102e2`, Safe transaction hash `0xd7d153fb41e1ccd7bb6a89a9d16943c5a7bc7b40a9a160da93e73e83c42aa90b`, nonce 2 and native value 0. It specifies no gas refund, with zero safeTxGas, baseGas and gasPrice, and zero gasToken and refundReceiver addresses.

Arbot reports an ERC-20 allowance call to `0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48` for `0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae`, then a call to `0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae` whose function remains undecoded. See F2–F5 for the sources and cutoff.

## Leads

- `0xc84a0928632382e75c543acced101b9525027362`: `APPROVED`, reason ``.
- `0x6d081448c04d9ef7cf8ecf54207b1931ecc25312`: `DENIED`, reason `R-4.3`.
- `0x101d59dbb8c5e70f45d52634f23800fca4fbe031`: `DENIED`, reason `R-4.3`.

The votes establish the disputed rule and supply no fact about value recipients.

## Evidence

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

The receiver's properties, Safe settings of any recipient that is itself a Safe, and recipient-specific history and transfer queries are moot until an address is identified. Earlier activity with the directly called contract would not identify the recipients encoded in this batch.

## Conflicts

None observed.

## Excluded

The request's later execution and any resulting transfers or receiver addresses are excluded from this pre-proposal evidence. No decoded simulation output from the cutoff was obtained.
