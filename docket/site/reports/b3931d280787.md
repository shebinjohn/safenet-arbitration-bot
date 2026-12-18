# Draft ruling for `0xb3931d2807874200388a0bb9055a4c3ca9899229d3deb53edf27e8943367c2c0`

> **No case accepted.** Human review: required. The Council decides the onchain ruling.

## Verdict

**Not accepted under `R-4.6`.** The review reached no accepted verdict. Human review: required.

## Request

| Request | Detail |
| --- | --- |
| Request ID | `0xb3931d2807874200388a0bb9055a4c3ca9899229d3deb53edf27e8943367c2c0` |
| State | `FROZEN` in Gnosis Chain block [49826955](https://gnosisscan.io/block/49826955) |
| Deadline | Gnosis Chain block [50310795](https://gnosisscan.io/block/50310795) |
| Safe | [`0xd08edab229756aa26fc6ba458cc4feb64e8ff549`](https://arbiscan.io/address/0xd08edab229756aa26fc6ba458cc4feb64e8ff549) on Arbitrum One |
| Safe transaction | `0xdf3cf7386f85df9867e36016a0b4328ab30c723e1b3a2641ff7beb44c8c3484c`, nonce 21 |
| Proposal | 2026-12-17T00:24:20Z, [Gnosis Chain transaction](https://gnosisscan.io/tx/0xc4c899d65fff0a4f5d9d1366398bd0300b5a990fb5aadc47bae841bf2e6e19c4) |
| Evidence cutoff | Safe block [533996923](https://arbiscan.io/block/533996923) |
| Charter | `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`, referenced by `charter.safenet-gov.eth` at Ethereum block [26646451](https://etherscan.io/block/26646451) |
| Sentinel fees | Fee 400000, bond 800000000, slash amount 400000 |

## Transaction

| Field | Value |
| --- | --- |
| To | [`0xed127ec2569fa7a1d7e4708898061c9c41f5ed27`](https://arbiscan.io/address/0xed127ec2569fa7a1d7e4708898061c9c41f5ed27) |
| Operation | `CALL` |
| Value | 0 wei |
| Refund | safeTxGas 0, baseGas 0, gasPrice 0, gasToken `0x0000000000000000000000000000000000000000`, refundReceiver `0x0000000000000000000000000000000000000000` |
| Calldata | Full input in `request.json` |

The Safe [executed the transaction](https://arbiscan.io/tx/0x29da22b5862fa630222254bd51921e1bd101c957de9af9de35a2ec1b44f74872) with timing `after-freeze`. This later execution is status only under § 3.6.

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
| [`0xed127ec2569fa7a1d7e4708898061c9c41f5ed27`](https://arbiscan.io/address/0xed127ec2569fa7a1d7e4708898061c9c41f5ed27) | Contract code present. Sourcify returned no verified ABI match for this snapshot. The proposed function was undecoded. |

Source: `arbot calls -abi` at the Safe block, with source details and observation times in the evidence summary.

**Safe history.** The bounded set has no successful prior decoded listed call to this request's direct target. This comparison does not cover nested calls or module transactions. The comparison does not establish equivalent behavior for the new calls.

## Onchain evidence for review

- [Proposal transaction](https://gnosisscan.io/tx/0xc4c899d65fff0a4f5d9d1366398bd0300b5a990fb5aadc47bae841bf2e6e19c4)
- [Safe `0xd08edab229756aa26fc6ba458cc4feb64e8ff549`](https://arbiscan.io/address/0xd08edab229756aa26fc6ba458cc4feb64e8ff549)
- [Transaction target `0xed127ec2569fa7a1d7e4708898061c9c41f5ed27`](https://arbiscan.io/address/0xed127ec2569fa7a1d7e4708898061c9c41f5ed27)

## Precedents

No precedent was applied to decide a verdict.

## Sentinel votes

The denied reasons identify the disputed rules under § 2.14.

| Sentinel | Vote | Reason | Cited rules |
| --- | --- | --- | --- |
| [`0xc84a0928632382e75c543acced101b9525027362`](https://gnosisscan.io/address/0xc84a0928632382e75c543acced101b9525027362) | APPROVED | — | — |
| [`0x6d081448c04d9ef7cf8ecf54207b1931ecc25312`](https://gnosisscan.io/address/0x6d081448c04d9ef7cf8ecf54207b1931ecc25312) | DENIED | `R-4.6` | `R-4.6` |

## Weaknesses and gaps

- **G1 (decisive).** Public security flags for known target accounts and address arguments `0xed127ec2569fa7a1d7e4708898061c9c41f5ed27`, and for any nested targets not yet identifiable. No trusted provider is integrated. The presence or absence of a reliable warning has not been established.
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
