# Draft ruling for `0xb167373ccbe5cb6b5ccc4aa0bbdb23a3048a1fac66526f5c4f62ea1698997b78`

> **No case accepted.** Human review: required. The Council decides the onchain ruling.

## Verdict

**Not accepted under `R-4.6`.** The review reached no accepted verdict. Human review: required.

## Request

| Request | Detail |
| --- | --- |
| Request ID | `0xb167373ccbe5cb6b5ccc4aa0bbdb23a3048a1fac66526f5c4f62ea1698997b78` |
| State | `FROZEN` in Gnosis Chain block [49843406](https://gnosisscan.io/block/49843406) |
| Deadline | Gnosis Chain block [50327246](https://gnosisscan.io/block/50327246) |
| Safe | [`0xd08edab229756aa26fc6ba458cc4feb64e8ff549`](https://arbiscan.io/address/0xd08edab229756aa26fc6ba458cc4feb64e8ff549) on Arbitrum One |
| Safe transaction | `0x130dccbc9025854c8f3ef256983887433a135de4747ca0181fe6b2f6e7de7087`, nonce 23 |
| Proposal | 2026-12-17T23:39:40Z, [Gnosis Chain transaction](https://gnosisscan.io/tx/0x3eaf4c2d49ec739430b6a7cdb597ae1cbe98048f1423b5876fc7862a4d2545bc) |
| Evidence cutoff | Safe block [534301226](https://arbiscan.io/block/534301226) |
| Charter | `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`, referenced by `charter.safenet-gov.eth` at Ethereum block [26653406](https://etherscan.io/block/26653406) |
| Sentinel fees | Fee 400000, bond 800000000, slash amount 400000 |

## Transaction

| Field | Value |
| --- | --- |
| To | [`0x9641d764fc13c8b624c04430c7356c1c7c8102e2`](https://arbiscan.io/address/0x9641d764fc13c8b624c04430c7356c1c7c8102e2) |
| Operation | `DELEGATECALL` |
| Value | 0 wei |
| Refund | safeTxGas 0, baseGas 0, gasPrice 0, gasToken `0x0000000000000000000000000000000000000000`, refundReceiver `0x0000000000000000000000000000000000000000` |
| Calldata | Full input in `request.json` |

The Safe [executed the transaction](https://arbiscan.io/tx/0x311e855bb6ffd17967c0cd39b8ae3787f9d61f296907d5ce6603165d47f85ac1) with timing `after-freeze`. This later execution is status only under § 3.6.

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
| [`0x820fc04d9c5da3041b7a6ffecfc82ee6f4b37b21`](https://arbiscan.io/address/0x820fc04d9c5da3041b7a6ffecfc82ee6f4b37b21) | Contract code present. Sourcify returned no verified ABI match for this snapshot. The proposed function was undecoded. |
| [`0xfd8267ab87b4af3551ff626b1db097289f59c522`](https://arbiscan.io/address/0xfd8267ab87b4af3551ff626b1db097289f59c522) | Contract code present. Sourcify returned no verified ABI match for this snapshot. The proposed function was undecoded. |
| [`0xc46b4a09de7471c8242bb72aa2da43b86ba65b74`](https://arbiscan.io/address/0xc46b4a09de7471c8242bb72aa2da43b86ba65b74) | Contract code present. Sourcify returned no verified ABI match for this snapshot. The proposed function was undecoded. |
| [`0x78d809e713062ea2710efb42b0caa8ecec1468c9`](https://arbiscan.io/address/0x78d809e713062ea2710efb42b0caa8ecec1468c9) | Contract code present. Sourcify returned no verified ABI match for this snapshot. The proposed function was undecoded. |
| [`0xd4c52ff5923063bba0bd9de1d93bd19b429b637b`](https://arbiscan.io/address/0xd4c52ff5923063bba0bd9de1d93bd19b429b637b) | Contract code present. Sourcify returned no verified ABI match for this snapshot. The proposed function was undecoded. |
| [`0xa50aeff969794064ded7dad27906dc84dacefd44`](https://arbiscan.io/address/0xa50aeff969794064ded7dad27906dc84dacefd44) | Contract code present. Sourcify returned no verified ABI match for this snapshot. The proposed function was undecoded. |
| [`0x67c3f47d9c4e55415afe02104ced34f151e7009b`](https://arbiscan.io/address/0x67c3f47d9c4e55415afe02104ced34f151e7009b) | Contract code present. Sourcify returned no verified ABI match for this snapshot. The proposed function was undecoded. |
| [`0x648b5611315fd34c15d4567bf2aa2acb0a169d13`](https://arbiscan.io/address/0x648b5611315fd34c15d4567bf2aa2acb0a169d13) | Contract code present. Sourcify returned no verified ABI match for this snapshot. The proposed function was undecoded. |

Source: `arbot calls -abi` at the Safe block, with source details and observation times in the evidence summary.

**Safe history.** Prior successful Safe execution `0x7ae654b288bfdec3268bc28f016df3c7c4088ca9deeb99a99caf7f09e6332b13` in Arbitrum block 534002928 lists call target(s) `0xc46b4a09de7471c8242bb72aa2da43b86ba65b74`. The comparison does not establish equivalent behavior for the new calls.

## Onchain evidence for review

- [Proposal transaction](https://gnosisscan.io/tx/0x3eaf4c2d49ec739430b6a7cdb597ae1cbe98048f1423b5876fc7862a4d2545bc)
- [Safe `0xd08edab229756aa26fc6ba458cc4feb64e8ff549`](https://arbiscan.io/address/0xd08edab229756aa26fc6ba458cc4feb64e8ff549)
- [Transaction target `0x9641d764fc13c8b624c04430c7356c1c7c8102e2`](https://arbiscan.io/address/0x9641d764fc13c8b624c04430c7356c1c7c8102e2)

## Precedents

No precedent was applied to decide a verdict.

## Sentinel votes

The denied reasons identify the disputed rules under § 2.14.

| Sentinel | Vote | Reason | Cited rules |
| --- | --- | --- | --- |
| [`0x6d081448c04d9ef7cf8ecf54207b1931ecc25312`](https://gnosisscan.io/address/0x6d081448c04d9ef7cf8ecf54207b1931ecc25312) | DENIED | `R-4.6` | `R-4.6` |
| [`0xc84a0928632382e75c543acced101b9525027362`](https://gnosisscan.io/address/0xc84a0928632382e75c543acced101b9525027362) | APPROVED | — | — |

## Weaknesses and gaps

- **G1 (decisive).** Public security flags for known target accounts and address arguments `0x9641d764fc13c8b624c04430c7356c1c7c8102e2`, `0x820fc04d9c5da3041b7a6ffecfc82ee6f4b37b21`, `0xfd8267ab87b4af3551ff626b1db097289f59c522`, `0xc46b4a09de7471c8242bb72aa2da43b86ba65b74`, `0x78d809e713062ea2710efb42b0caa8ecec1468c9`, `0xd4c52ff5923063bba0bd9de1d93bd19b429b637b`, `0xa50aeff969794064ded7dad27906dc84dacefd44`, `0x67c3f47d9c4e55415afe02104ced34f151e7009b`, `0x648b5611315fd34c15d4567bf2aa2acb0a169d13`, and for any nested targets not yet identifiable. No trusted provider is integrated. The presence or absence of a reliable warning has not been established.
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
