# Draft ruling for `0x920f809b38283620adfec8ab9f2fadbc9cf74cf8a1644243cfac258e16fdcc1f`

> **No case accepted.** Human review: required. The Council decides the onchain ruling.

## Verdict

**Not accepted under `R-4.3`.** The proposal identifies the approved spender, but the available proposal-time evidence does not establish who ultimately receives the value. The standing bridge rule stopped the review before judgment. No Council vote is proposed in this report.

## Request

| Request | Detail |
| --- | --- |
| Request ID | `0x920f809b38283620adfec8ab9f2fadbc9cf74cf8a1644243cfac258e16fdcc1f` |
| State | `FROZEN` in Gnosis Chain block [49790364](https://gnosisscan.io/block/49790364) |
| Deadline | Gnosis Chain block [50274204](https://gnosisscan.io/block/50274204) |
| Safe | [`0x49fa954b6c2cd14b4b3604ef1cc17ced20a9e42c`](https://arbiscan.io/address/0x49fa954b6c2cd14b4b3604ef1cc17ced20a9e42c) on Arbitrum One |
| Safe transaction | `0x5abf0077c066e7632cd9aff0e3a29eec3a1a04829056dbc38ee19bc8da0fa033`, nonce 5 |
| Proposal | 2026-12-14T20:40:45Z, [Gnosis Chain transaction](https://gnosisscan.io/tx/0x00c0533725da8d8783536bf40ba85d94ea83a5485fe9f6f93229e67f22763c50) |
| Evidence cutoff | Safe block [533336547](https://arbiscan.io/block/533336547) |
| Charter | `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`, referenced by `charter.safenet-gov.eth` at Ethereum block [26630972](https://etherscan.io/block/26630972) |
| Sentinel fees | Fee 400000, bond 800000000, slash amount 400000 |

## Transaction

| Field | Value |
| --- | --- |
| To | [`0xa83c336b20401af773b6219ba5027174338d1836`](https://arbiscan.io/address/0xa83c336b20401af773b6219ba5027174338d1836) |
| Operation | `DELEGATECALL` |
| Value | 0 wei |
| Refund | safeTxGas 0, baseGas 0, gasPrice 0, gasToken `0x0000000000000000000000000000000000000000`, refundReceiver `0x0000000000000000000000000000000000000000` |
| Calldata | Full input in `request.json` |

The Safe [executed the transaction](https://arbiscan.io/tx/0xa59cdbd0e5e6748f31c7ce6c00bf1c6b7f8f9a68f537ce3114227cbc10098748) with timing `after-freeze`. This later execution is status only under § 3.6.

## Charter provisions

### R-4.3 — Value-target manipulation

> A transaction is insecure if it sends value to a recipient address outside the expected target set.

### § 3.8 — Ambiguity

> If admissible evidence is genuinely evenly balanced on a material security question, the Council rules the transaction insecure.

## Reasoning

1. The Safe's batch approves the LI.FI diamond to spend the token and then calls the same diamond. The decoded approval establishes a permission and the diamond address. It does not establish the value recipients for § 2.4.
2. The available ABI for the directly called account did not decode the second call or its recipient fields. Without those fields, the review could not compare the recipients with the Safe's established onchain pattern, as R-4.3 requires.
3. The unresolved recipient is a decisive evidence gap. The evidence does not establish that the case is genuinely evenly balanced within § 3.8. Any later execution or competing use of the nonce remains status only.

## Material evidence

| Fact | Source | Relevance |
| --- | --- | --- |
| The batch approves `160612602737541696` base units at token contract [`0xe6c8d111337d0052b9d88bf5d7d55b7f8385acd3`](https://arbiscan.io/address/0xe6c8d111337d0052b9d88bf5d7d55b7f8385acd3) for [`0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae`](https://arbiscan.io/address/0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae). | `arbot calls` at the Safe block | Identifies the spender and allowance. |
| The second batched call targets that same diamond with zero native value. Its function arguments are unresolved. | `arbot calls` at the Safe block and the ABI observations in `evidence.md` | Establishes the next contract on the route without identifying the value recipients. |
| The proposal records no protocol purpose. | `request.json` | Supplies no independent recipient explanation. |

## Onchain evidence for review

- [Proposal transaction](https://gnosisscan.io/tx/0x00c0533725da8d8783536bf40ba85d94ea83a5485fe9f6f93229e67f22763c50)
- [Safe `0x49fa954b6c2cd14b4b3604ef1cc17ced20a9e42c`](https://arbiscan.io/address/0x49fa954b6c2cd14b4b3604ef1cc17ced20a9e42c)
- [Transaction target `0xa83c336b20401af773b6219ba5027174338d1836`](https://arbiscan.io/address/0xa83c336b20401af773b6219ba5027174338d1836)

## Precedents

No precedent decided this request. A comparison with another bridge would require verifying the recipients of this particular call.

## Sentinel votes

The denied reasons identify the disputed rules under § 2.14.

| Sentinel | Vote | Reason | Cited rules |
| --- | --- | --- | --- |
| [`0x6d081448c04d9ef7cf8ecf54207b1931ecc25312`](https://gnosisscan.io/address/0x6d081448c04d9ef7cf8ecf54207b1931ecc25312) | DENIED | `R-4.3` | `R-4.3` |
| [`0xc84a0928632382e75c543acced101b9525027362`](https://gnosisscan.io/address/0xc84a0928632382e75c543acced101b9525027362) | APPROVED | — | — |

## Weaknesses and gaps

- **Decisive gap.** Verify the facet and identify the destination and fee recipients from proposal-time evidence, then compare the addresses with the Safe’s established pattern.
- The allowance is not evidence that the diamond transferred that amount or sent it to a particular recipient.
- The archive RPC refused the trace method on the companion proposal. No separate trace was attempted for this request.
- Human review: required. The evidence summary records the outstanding calls and limits.

## Recusals

For the Council to complete under § 5.2.

## Draft ruling context

No ruling context was drafted because the review reached no accepted verdict.

## Arbitration record

- The deterministic classifier returned no verdict.
- Evidence and decisive gaps: `evidence.md` and `evidence-summary.json`.
- The unresolved receiver fields triggered the early-stop rule before a judgment.
- Report check: `arbot check-report` returned no errors.
