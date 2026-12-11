# Draft ruling for `0xec3d3f69b9500ae7783f1169d3df484e400a8c13516b74fdbbf461f8fd889852`

> **Draft for Security Council review.** The Council decides the onchain ruling.

## Verdict

**Secure under `R-4.3`.** The judge accepted the proposal as an exact return to the Safe’s prior counterparty. The match is established by the earlier transfer log, the same token contract and the exact base-unit amount. **Human review: not flagged by the evidence review.**

## Request

| Request | Detail |
| --- | --- |
| Request ID | `0xec3d3f69b9500ae7783f1169d3df484e400a8c13516b74fdbbf461f8fd889852` |
| State | `FROZEN` in Gnosis Chain block [49722883](https://gnosisscan.io/block/49722883) |
| Deadline | Gnosis Chain block [50206723](https://gnosisscan.io/block/50206723) |
| Safe | [`0x10bf82acdf6e39eafb8a1248fca54dfae4068466`](https://etherscan.io/address/0x10bf82acdf6e39eafb8a1248fca54dfae4068466) on Ethereum Mainnet |
| Safe transaction | `0xbfc5e464a5bec8f155b8c4a3589d8706758807b2fe9c5c932234d135de9c1054`, nonce 0 |
| Proposal | 2026-12-10T21:20:35Z, [Gnosis Chain transaction](https://gnosisscan.io/tx/0x7ef9e99b1f7529f518b50a3edc1af2ba633f1cb42552f381149f91c2757ffa8c) |
| Evidence cutoff | Safe block [26602452](https://etherscan.io/block/26602452) |
| Charter | `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`, referenced by `charter.safenet-gov.eth` at Ethereum block [26602452](https://etherscan.io/block/26602452) |
| Sentinel fees | Fee 400000, bond 800000000, slash amount 400000 |

## Transaction

| Field | Value |
| --- | --- |
| To | [`0xe6bfd33f52d82ccb5b37e16d3dd81f9ffdabb195`](https://etherscan.io/address/0xe6bfd33f52d82ccb5b37e16d3dd81f9ffdabb195) |
| Operation | `CALL` |
| Value | 0 wei |
| Refund | safeTxGas 0, baseGas 0, gasPrice 0, gasToken `0x0000000000000000000000000000000000000000`, refundReceiver `0x0000000000000000000000000000000000000000` |
| Calldata | Full input in `request.json` |

The Safe [executed the transaction](https://etherscan.io/tx/0x7ade11933fad0cbb44a3b4c1a2180f6b2901238986e52abe02b6b49e809430f1) with timing `after-freeze`. This later execution is status only under § 3.6.

## Charter provisions

### R-4.3 — Value-target manipulation

> A transaction is insecure if it sends value to a recipient address outside the expected target set.

### § 3.8 — Ambiguity

> If admissible evidence is genuinely evenly balanced on a material security question, the Council rules the transaction insecure.

## Reasoning

The proposed recipient appears as the sender in the [prior ERC-20 transfer](https://etherscan.io/tx/0xf75807c56483cddd31db67f995b6e524bea14f979bd4455a7622084c9d192f97). Matching the Safe, the sender, the token contract, and the exact base-unit amount ties this recipient to the Safe's own proposal-time history.

1. **Identify the payee (§ 2.4, R-4.3).** The proposal calls token contract `0xe6bfd33f52d82ccb5b37e16d3dd81f9ffdabb195` with zero native value. The decoded `transfer(address,uint256)` names `0x738e8e6a0212d9f9f207f37a46c89e6abaa149d3` and 1000000000000000000 base units (F1). That address is the proposed value recipient.

   > A transaction is insecure if it sends value to a recipient address outside the expected target set.

   > The expected target set is the set of economically or permission-relevant target addresses consistent with the user’s established onchain pattern.

2. **Follow the chain evidence to this address (§ 2.4, § 3.8).** Before the snapshot, the same token contract emitted a transfer log of exactly that amount from the proposed payee to the requesting Safe (F2). The proposal reverses the sender and recipient roles in those recorded fields while matching the contract and amount (F5). The offchain index located the block. The sender, recipient and amount come from the chain log (F3). The exact address match establishes this particular payee as a prior counterparty and supports treating the payment as a return.

3. **Weigh the outstanding limitations (§ 3.7, § 3.8, R-4.3).** The lack of a protocol-recorded purpose leaves that factor neutral (F4). The exact match to the earlier sender weighs in favor of inclusion. The record establishes an address-level relationship without resolving who controls the accounts or what other transactions a wider search could uncover (G2, G3). G1 leaves token behavior and the eventual effects of the proposed call open. The decoded call and the prior log still provide evidence for the proposed recipient and its history. The record supplies no contrary evidence of comparable weight that would put this recipient outside the expected target set.

## Material evidence

- **F1** (`arbot calls`, Ethereum block 26602452): the zero-native-value root call to `0xe6bfd33f52d82ccb5b37e16d3dd81f9ffdabb195` decodes to `transfer(address,uint256)` for `0x738e8e6a0212d9f9f207f37a46c89e6abaa149d3` and 1000000000000000000 base units.
- **F2** (`arbot transfers -in -all -json -request-file request.json`, Ethereum block 26602445): the same contract emitted a `Transfer` log from that address to the requesting Safe for 1000000000000000000 base units in transaction `0xf75807c56483cddd31db67f995b6e524bea14f979bd4455a7622084c9d192f97`.
- **F3** (Safe Transaction Service index, observed 2026-12-11T09:13:15Z): the indexed inbound query used the index to identify the candidate block. The matching transfer's details were read from the chain log. The index does not establish complete history.
- **F4** (request `oracleData`, Gnosis block 49722876): `0x` supplies no protocol-recorded purpose.
- **F5** (derived from F1 and F2): the proposed payee, contract and amount match the earlier sender, contract and amount. The earlier log predates the Ethereum snapshot.

## Onchain evidence for review

- [Proposal transaction](https://gnosisscan.io/tx/0x7ef9e99b1f7529f518b50a3edc1af2ba633f1cb42552f381149f91c2757ffa8c)
- [Safe `0x10bf82acdf6e39eafb8a1248fca54dfae4068466`](https://etherscan.io/address/0x10bf82acdf6e39eafb8a1248fca54dfae4068466)
- [Transaction target `0xe6bfd33f52d82ccb5b37e16d3dd81f9ffdabb195`](https://etherscan.io/address/0xe6bfd33f52d82ccb5b37e16d3dd81f9ffdabb195)

## Precedents

- `0x3296fc227b790dcc866b4d5060408027c725e6a8c60bc8f262e87c35d75586cd` (secure). Applied. The Council treated an exact return to the earlier sender as consistent with the expected target set. That ruling concerns the same token contract, amount and payee as this proposal, with a different requesting Safe. Here the transfer log independently shows this payee sending that amount to this Safe.

## Sentinel votes

The denied reasons identify the disputed rules under § 2.14.

| Sentinel | Vote | Reason | Cited rules |
| --- | --- | --- | --- |
| [`0xc84a0928632382e75c543acced101b9525027362`](https://gnosisscan.io/address/0xc84a0928632382e75c543acced101b9525027362) | DENIED | `R-4.3` | `R-4.3` |
| [`0x6d081448c04d9ef7cf8ecf54207b1931ecc25312`](https://gnosisscan.io/address/0x6d081448c04d9ef7cf8ecf54207b1931ecc25312) | APPROVED | — | — |

## Weaknesses and gaps

- **G1:** A decoded call and a transfer log establish the recorded raw fields. They leave open token metadata, economic value and whether nonstandard token behavior could change the eventual effects.
- **G2:** The record does not establish who controls the recipient or cover its full history and public labels.
- **G3:** The indexed, indexed inbound query leaves unindexed history and standard-user comparisons open. The evidence does not establish that the identified transfer was the Safe's only inbound transfer.
- There is no protocol-recorded purpose. The address-specific match supports the verdict even with that evidentiary limit.

## Recusals

For the Council to complete under § 5.2.

## Draft ruling context

```text
---
precedents: 0x3296fc227b790dcc866b4d5060408027c725e6a8c60bc8f262e87c35d75586cd
tags: erc20-transfer, exact-return, prior-counterparty, expected-target-set
summary: A Safe proposes to return the exact token and amount previously sent by the recipient.
---

For Ethereum Mainnet Safe 0x10bf82acdf6e39eafb8a1248fca54dfae4068466, the proposed ERC-20 transfer returns 1000000000000000000 base units of 0xe6bfd33f52d82ccb5b37e16d3dd81f9ffdabb195 to 0x738e8e6a0212d9f9f207f37a46c89e6abaa149d3. The pre-proposal receipt records that address sending the Safe the exact same token and amount. The recipient is therefore a prior counterparty inside the expected target set under Charter bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre, R-4.3.
```

## Arbitration record

- Classification: `arbot classify` returned no deterministic verdict.
- The judge accepted `case-2.md`. See `oversight-2.md` and `judgment-1.md`.
- Report check: `arbot check-report` returned no errors.
