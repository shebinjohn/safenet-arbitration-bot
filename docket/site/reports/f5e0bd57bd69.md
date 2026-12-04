# Draft ruling for `0xf5e0bd57bd690beb1f5a42bca39274d61dd7967c96adebbf476f59b81040d6ac`

> **No case accepted.** Human review: required. This report records the unresolved evidence and gives no proposed vote for the Council.

## Verdict

**Not accepted under `R-4.3`.** Evidence collection established the approval and the call to the LI.FI diamond. The evidence did not establish the value recipients needed for the expected-target-set analysis. The standing bridge rule stopped the case before judgment. No Council action is proposed in this report.

## Request

| Request | Detail |
| --- | --- |
| Request ID | `0xf5e0bd57bd690beb1f5a42bca39274d61dd7967c96adebbf476f59b81040d6ac` |
| State | `FROZEN` in Gnosis Chain block [49609656](https://gnosisscan.io/block/49609656) |
| Deadline | Gnosis Chain block [50093496](https://gnosisscan.io/block/50093496) |
| Safe | [`0x39a3c202dd07bd3285e7deed94446cf680576b49`](https://etherscan.io/address/0x39a3c202dd07bd3285e7deed94446cf680576b49) on Ethereum Mainnet |
| Safe transaction | `0xd7d153fb41e1ccd7bb6a89a9d16943c5a7bc7b40a9a160da93e73e83c42aa90b`, nonce 2 |
| Proposal | 2026-12-04T05:14:50Z, [Gnosis Chain transaction](https://gnosisscan.io/tx/0x5fe39f6978c0d4d32d3005aac330cc78fbc675468c4639cffec4ae1bd637ffa0) |
| Evidence cutoff | Safe block [26554635](https://etherscan.io/block/26554635) |
| Charter | `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`, referenced by `charter.safenet-gov.eth` at Ethereum block [26554635](https://etherscan.io/block/26554635) |
| Sentinel fees | Fee 400000, bond 800000000, slash amount 400000 |

## Transaction

| Field | Value |
| --- | --- |
| To | [`0x9641d764fc13c8b624c04430c7356c1c7c8102e2`](https://etherscan.io/address/0x9641d764fc13c8b624c04430c7356c1c7c8102e2) |
| Operation | `DELEGATECALL` |
| Value | 0 wei |
| Refund | safeTxGas 0, baseGas 0, gasPrice 0, gasToken `0x0000000000000000000000000000000000000000`, refundReceiver `0x0000000000000000000000000000000000000000` |
| Calldata | Full input in `request.json` |

The Safe [executed the transaction](https://etherscan.io/tx/0x48e76b6fa1580bf443365a766f79c48eacc6262bd4c814881979fdee09a3eb43) with timing `after-freeze`. This later execution is status only under § 3.6.

## Charter provisions

### R-4.3 — Value-target manipulation

> A transaction is insecure if it sends value to a recipient address outside the expected target set.

### § 3.8 — Ambiguity

> If admissible evidence is genuinely evenly balanced on a material security question, the Council rules the transaction insecure.

## Reasoning

1. The Safe proposes a MultiSendCallOnly batch. It approves the LI.FI diamond to spend USDC, then calls the diamond. The spender and call target identify an intermediary. They leave the addresses that would ultimately receive value unresolved under § 2.4.
2. The verified ABI for the diamond itself did not decode the second call. The bridge receiver fields remain unread. Both snapshot trace attempts were rate-limited before returning a trace. Without the destination addresses, the comparison required by R-4.3 cannot be made on the evidence collected.
3. Receiving no answer about a material fact does not establish that the evidence is genuinely evenly balanced under § 3.8. The later execution is status only and does not supply pre-proposal evidence.

## Material evidence

| Fact | Source | Relevance |
| --- | --- | --- |
| The proposed batch approves 1000000000 base units of USDC to the LI.FI diamond, then calls that address. | `arbot calls -abi` at the Safe block | Places the diamond on the transaction path. |
| The diamond's verified ABI leaves the second call undecoded. | `arbot calls -abi` at the Safe block | Leaves the actual bridge receivers unresolved. |
| The protocol supplied no recorded purpose. | `request.json` | The request offers no independent recipient explanation. |

## Onchain evidence for review

- [Proposal transaction](https://gnosisscan.io/tx/0x5fe39f6978c0d4d32d3005aac330cc78fbc675468c4639cffec4ae1bd637ffa0)
- [Safe `0x39a3c202dd07bd3285e7deed94446cf680576b49`](https://etherscan.io/address/0x39a3c202dd07bd3285e7deed94446cf680576b49)
- [Transaction target `0x9641d764fc13c8b624c04430c7356c1c7c8102e2`](https://etherscan.io/address/0x9641d764fc13c8b624c04430c7356c1c7c8102e2)

## Precedents

No precedent was applied to decide the verdict. The current request's destination must be identified before comparing its recipient history with an earlier ruling.

## Sentinel votes

The denied reasons identify the disputed rules under § 2.14.

| Sentinel | Vote | Reason | Cited rules |
| --- | --- | --- | --- |
| [`0xc84a0928632382e75c543acced101b9525027362`](https://gnosisscan.io/address/0xc84a0928632382e75c543acced101b9525027362) | APPROVED | — | — |
| [`0x6d081448c04d9ef7cf8ecf54207b1931ecc25312`](https://gnosisscan.io/address/0x6d081448c04d9ef7cf8ecf54207b1931ecc25312) | DENIED | `R-4.3` | `R-4.3` |
| [`0x101d59dbb8c5e70f45d52634f23800fca4fbe031`](https://gnosisscan.io/address/0x101d59dbb8c5e70f45d52634f23800fca4fbe031) | DENIED | `R-4.3` | `R-4.3` |

## Weaknesses and gaps

- **Decisive gap.** Identify the value recipients, including the LayerSwap depository and destination receiver, by matching the diamond call to its verified facet and decoding the tuple fields against the proposal-time state.
- The snapshot trace attempts returned HTTP 429. No trace-based conclusion was drawn.
- Check the identified addresses against the Safe's established onchain pattern before making an R-4.3 determination.
- Human review: required. An unavailable node answer or undecoded field does not establish a recipient.

## Recusals

For the Council to complete under § 5.2.

## Draft ruling context

No ruling context was drafted because the workflow reached no accepted verdict.

## Arbitration record

- Classification: `arbot classify` returned no deterministic verdict.
- Evidence and decisive gap: `evidence.md` and `evidence-summary.json`.
- The bridge receiver gap triggered the early-stop rule before the prosecutor or judge stage.
- Report check: `arbot check-report` returned no errors.
