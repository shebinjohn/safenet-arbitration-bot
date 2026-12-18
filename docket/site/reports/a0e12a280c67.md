# Draft ruling for `0xa0e12a280c6752745dbcb684d35386332bc73ca9dce38f1c2b7039dee94ed5db`

> **No case accepted.** Human review: required. The Council decides the onchain ruling.

## Verdict

**Not accepted under `R-4.6`.** The review reached no accepted verdict. Human review: required.

## Request

| Request | Detail |
| --- | --- |
| Request ID | `0xa0e12a280c6752745dbcb684d35386332bc73ca9dce38f1c2b7039dee94ed5db` |
| State | `FROZEN` in Gnosis Chain block [49827274](https://gnosisscan.io/block/49827274) |
| Deadline | Gnosis Chain block [50311114](https://gnosisscan.io/block/50311114) |
| Safe | [`0xd08edab229756aa26fc6ba458cc4feb64e8ff549`](https://arbiscan.io/address/0xd08edab229756aa26fc6ba458cc4feb64e8ff549) on Arbitrum One |
| Safe transaction | `0xaababd64e9b03abc6180040401cb57bd9f8fc3a035c276ad8e7e46622c548919`, nonce 22 |
| Proposal | 2026-12-17T00:51:20Z, [Gnosis Chain transaction](https://gnosisscan.io/tx/0x2e0fc44899dbd613ce6f555c50782fb9caf82be57fc0582bbf2516a6fe9ac225) |
| Evidence cutoff | Safe block [534002783](https://arbiscan.io/block/534002783) |
| Charter | `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`, referenced by `charter.safenet-gov.eth` at Ethereum block [26646586](https://etherscan.io/block/26646586) |
| Sentinel fees | Fee 400000, bond 800000000, slash amount 400000 |

## Transaction

| Field | Value |
| --- | --- |
| To | [`0xc46b4a09de7471c8242bb72aa2da43b86ba65b74`](https://arbiscan.io/address/0xc46b4a09de7471c8242bb72aa2da43b86ba65b74) |
| Operation | `CALL` |
| Value | 0 wei |
| Refund | safeTxGas 0, baseGas 0, gasPrice 0, gasToken `0x0000000000000000000000000000000000000000`, refundReceiver `0x0000000000000000000000000000000000000000` |
| Calldata | Full input in `request.json` |

The Safe [executed the transaction](https://arbiscan.io/tx/0x7ae654b288bfdec3268bc28f016df3c7c4088ca9deeb99a99caf7f09e6332b13) with timing `after-freeze`. This later execution is status only under § 3.6.

## Charter provisions

### R-4.6 — Known malicious or compromised target

> A transaction is insecure if it interacts with an address or contract where admissible evidence supports a reasonable finding that the target is malicious, compromised, exploited, or otherwise high-risk before the Council ruling.

### § 3.8 — Ambiguity

> If admissible evidence is genuinely evenly balanced on a material security question, the Council rules the transaction insecure.

## Reasoning

The proposal-time read identified the called accounts and their code. Sourcify returned no verified ABI match for the targets listed below, and neither the built-in decoder nor the available ABI identified the proposed function at those targets. The deterministic classifier returned no verdict. These gaps leave the effects and risk of the interactions unresolved. The reviewed evidence did not supply a supported finding under R-4.6 or establish the genuine balance required by § 3.8. The prosecutor identified evidence needed to proceed, so the review reached no judgment.

## Material evidence

| Call target | Proposal-time finding |
| --- | --- |
| [`0xc46b4a09de7471c8242bb72aa2da43b86ba65b74`](https://arbiscan.io/address/0xc46b4a09de7471c8242bb72aa2da43b86ba65b74) | Contract code present. Sourcify returned no verified ABI match for this snapshot. The proposed function was undecoded. |

Source: `arbot calls -abi` at the Safe block, with source details and observation times in the evidence summary.

**Safe history.** The bounded set has no successful prior decoded listed call to this request's direct target. This comparison does not cover nested calls or module transactions. The comparison does not establish equivalent behavior for the new calls.

## Onchain evidence for review

- [Proposal transaction](https://gnosisscan.io/tx/0x2e0fc44899dbd613ce6f555c50782fb9caf82be57fc0582bbf2516a6fe9ac225)
- [Safe `0xd08edab229756aa26fc6ba458cc4feb64e8ff549`](https://arbiscan.io/address/0xd08edab229756aa26fc6ba458cc4feb64e8ff549)
- [Transaction target `0xc46b4a09de7471c8242bb72aa2da43b86ba65b74`](https://arbiscan.io/address/0xc46b4a09de7471c8242bb72aa2da43b86ba65b74)

## Precedents

No precedent was applied to decide a verdict.

## Sentinel votes

The denied reasons identify the disputed rules under § 2.14.

| Sentinel | Vote | Reason | Cited rules |
| --- | --- | --- | --- |
| [`0xc84a0928632382e75c543acced101b9525027362`](https://gnosisscan.io/address/0xc84a0928632382e75c543acced101b9525027362) | APPROVED | — | — |
| [`0x6d081448c04d9ef7cf8ecf54207b1931ecc25312`](https://gnosisscan.io/address/0x6d081448c04d9ef7cf8ecf54207b1931ecc25312) | DENIED | `R-4.6` | `R-4.6` |

## Weaknesses and gaps

- **G1 (decisive).** Public security flags for known target accounts and address arguments `0xc46b4a09de7471c8242bb72aa2da43b86ba65b74`, and for any nested targets not yet identifiable. No trusted provider is integrated. The presence or absence of a reliable warning has not been established.
- **G2 (decisive).** Verified behavior, access-control context and complete nested target or created-contract inventory at the request snapshot. The top-level target and ABI lookup do not establish effects or resolve all delegated or nested calls. Any created runtime bytecode requires separate evidence.
- **G3.** Complete prior Safe interactions with the targets and independently confirmed deployment provenance and age. The nonce history was reported complete, but module transactions remain outside it. No separate verified creator or deployment provenance was obtained.

- Human review: required. Public security flags were unavailable through `arbot`.

## Recusals

For the Council to complete under § 5.2.

## Draft ruling context

The review reached no draft ruling context.

## Arbitration record

- Evidence and outstanding items: `evidence.md` and `evidence-summary.json`.
- Prosecutor evidence request: `evidence-requests-1.md`.
- Report check: `arbot check-report` returned no errors.
