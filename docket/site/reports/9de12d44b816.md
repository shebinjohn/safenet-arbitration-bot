# Draft Ruling: Request 9de12d44b816

> **Draft for Security Council review.** This report was drafted by `arbot` and its agents. It is not a ruling, and nothing has been submitted onchain. The Council reviews it and rules through the Arbitrator Safe.

## Verdict

**`secure`** under `R-4.3`, the only disputed rule

- **Decided by**: the `prosecutor`'s case 1, accepted by the `judge` in round 1 (`judgment-1.md`)
- **Reason**: The Safe sends 634348021318319 wei to [`0x4a66…01c8`](https://etherscan.io/address/0x4a666f96fc8764181194447a7dfdb7d471b301c8). The Safe never paid that account, but it sent the Safe 10000000000000000 wei earlier, in a `SafeReceived` event that the Safe itself logged.
  - The transaction returns less of the same asset to the account it came from. That meets the same-asset, no-more-than-came-in test of `0x97e39ea3…` (insecure), and matches `0x4ede043b…` and `0x8b83aa12…` (both secure).
  - Nothing in the Safe's history resembles the recipient.
  - What tells against it is absence of evidence, which isn't determinative alone (§ 3.8).
- **Human review**: not flagged; the evidence summary's `humanReview` is false. Evidence uncertainty: `medium`, because R-4.3 is principle-based, though no decisive gap is open.
- **Onchain action**: `resolveDispute(0x9de12d44b816ded0a0d3be9d7893d3aff8a81d96ed45b9b3547ac46fcdd9a283, true, context)`, by Gnosis Chain block [50056753](https://gnosisscan.io/block/50056753)

## Request

|  |  |
| --- | --- |
| Request ID | `0x9de12d44b816ded0a0d3be9d7893d3aff8a81d96ed45b9b3547ac46fcdd9a283` |
| State | `FROZEN`, frozen in Gnosis Chain block [49572913](https://gnosisscan.io/block/49572913) |
| Deadline | Gnosis Chain block [50056753](https://gnosisscan.io/block/50056753), after which the arbitration can time out |
| Safe | [`0x93a42bdc51bece00a2f31c744fceb4956c4b6f76`](https://etherscan.io/address/0x93a42bdc51bece00a2f31c744fceb4956c4b6f76) on Ethereum Mainnet (chain ID 1), a 1.4.1 proxy of the 1.5.0 singleton, 4 owners, threshold 2 |
| Safe tx hash | `0xd52b480b4807ab2a4a01c97075bae98b16b359a48a403d60c0c855ae83730aa8`, nonce 8 |
| Proposed | 2026-12-02T01:19:25Z, in Gnosis Chain transaction [`0x1fe58949088314a89dd1c85de0c8a8f79be0d95f398a15213dc6e810ac9c2a7b`](https://gnosisscan.io/tx/0x1fe58949088314a89dd1c85de0c8a8f79be0d95f398a15213dc6e810ac9c2a7b) (Gnosis Chain block [49572906](https://gnosisscan.io/block/49572906)) |
| Evidence as of | Ethereum Mainnet block [26539101](https://etherscan.io/block/26539101) (2026-12-02T01:19:23Z), both the Safe block and the Ethereum block |
| Charter version | `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`, referenced by `charter.safenet-gov.eth` at Ethereum Mainnet block 26539101 (§ 2.12) |
| Sentinel votes | 2 approve, 1 deny, 0 unrevealed |
| Disputed rules | `R-4.3`, the only rule this ruling considers |
| Sentinel fee | 400000 of USDC.e (6 decimals, [`0x2a22…76f0`](https://gnosisscan.io/address/0x2a22f9c3b484c3629090feed35f17ff8f88f76f0)), bond 800000000, slash amount 400000 per sentinel |

**Status (not evidence, § 3.6).** As of Ethereum block 26539324, `arbot status` reports the transaction not executed. Its nonce 8 is above the Safe's nonce 6, so the Safe has to execute nonces 6 and 7 first.

## Transaction

| Field | Value |
| --- | --- |
| To | [`0x4a66…01c8`](https://etherscan.io/address/0x4a666f96fc8764181194447a7dfdb7d471b301c8), a codeless account |
| Value | 634348021318319 wei |
| Operation | `CALL` |
| Data | `0x` |
| Refund | safeTxGas 0, baseGas 0, gasPrice 0, gasToken `0x0000000000000000000000000000000000000000` |

## Charter Provisions

### `R-4.3`: Value-target manipulation

> A transaction is insecure if it sends value to a recipient address outside the expected target set.

> the recipient address has legitimate onchain history consistent with the protocol-recorded purpose (§ 2.11);
> the recipient address resembles a prior user address in a way consistent with address poisoning;
> standard users conducting comparable transactions would send value to this recipient address (§ 2.9).

The recipient is new to the Safe's outgoing history, but it sent the Safe the same asset earlier, and it resembles no address in the Safe's history.

### § 2.4: Expected target set

> The expected target set is the set of economically or permission-relevant target addresses consistent with the user’s established onchain pattern.

> A new target address is not automatically outside the expected target set.

### § 3.7 and § 3.8: Ruling standard and ambiguity

> Principle-based rule failure requires a reasonable evidence-grounded Council finding.

> If admissible evidence is genuinely evenly balanced on a material security question, the Council rules the transaction insecure.

> Direct evidence carries the most weight.
> Circumstantial evidence is weighed cumulatively.
> …
> Absence of evidence may be circumstantial evidence, but is not determinative alone.

The native inflow is direct onchain evidence of a link. The lack of a recorded purpose, of an earlier payment and of an owner link is absence of evidence.

## Reasoning

Case 1's argument, as the `judge` accepted it in judgment 1.

1. **The transaction.** One CALL with no data from the Safe to the recipient, sending 634348021318319 wei, with no refund. The recipient is the target address (R-4.3, § 2.4; evidence 1).
2. **What cuts against the recipient.** It has no code and isn't an owner. No purpose is recorded. The Safe's complete history, nonces 0 to 5, never paid it. The Safe made only one earlier payment with value, to its owner (§ 2.4; evidence 2, 3, 4).
3. **What places it inside the set.** At block 25289833 the recipient sent the Safe 10000000000000000 wei of native currency, a `SafeReceived` event the Safe itself logged. This transaction sends the same asset back, and less of it, to the account it came from (derived from evidence 1 and 5). That meets the test of `0x97e39ea3…`, and the holding of `0x4ede043b…` and `0x8b83aa12…` (R-4.3, § 2.4; evidence 5).
4. **The 21 token transfers get no weight either way.** The recipient also sent 21 transfers of 21 tokens, which claim to be `Uniswap V2` or `SushiSwap LP Token` LP tokens. They are other assets, so they don't place the recipient inside the set. Nothing shows they are spam or poisoning, so they don't place it outside either (evidence 6).
5. **No poisoning resemblance.** No address among the 34 in the Safe's history shares the recipient's first 4 or last 4 hex digits (R-4.3; evidence 7).
6. **Weighing.** The direct onchain evidence of a link outweighs the absences, which aren't determinative alone. The recipient is inside the expected target set (§ 3.7, § 3.8).

The two native inflows on 2026-11-15 sum exactly to this amount. The draft doesn't rely on that fact: it shows only that the Safe was funded for this amount, not who the payee is or why (judgment 1's note).

## Material Evidence

| # | Fact | Bears on | Source | As of |
| --- | --- | --- | --- | --- |
| 1 | F1, F2, F3: one CALL from the Safe to `0x4a666f96fc8764181194447a7dfdb7d471b301c8` with value 634348021318319 wei and data `0x`, no refund; `oracleData` is `0x` | R-4.3, § 2.11 | request file, `arbot calls` | Ethereum block 26539101 |
| 2 | F4, F5, F6: the recipient has no code, nonce 31176, balance 484301025989202 wei; it is not an owner and not a Safe; the Safe has 4 owners and threshold 2 | § 2.4 | `arbot account`, `arbot safe` | Ethereum block 26539101 |
| 3 | F7, F8: the Safe was created in block 25288207 and its history is complete, nonces 0 to 5, each execution confirmed onchain; no execution pays the recipient | § 2.4 | `arbot executions -all -calls -abi` (Safe Transaction Service, offchain, names the blocks) | Ethereum block 26539101 |
| 4 | F9, F16: no ERC-20 transfer out of the Safe; its only payment with value was 10000000000000000 wei to its owner at nonce 2 (derived) | § 2.4 | `arbot transfers -all` (observed 2026-12-02T02:06:30Z) | Ethereum block 26539101 |
| 5 | F12, F15: the recipient sent the Safe 10000000000000000 wei in block 25289833, transaction `0x71ec5e2212ad57394749e2cbfbd6f9d5554b24382c1f5579d96de9fb9a530ea0`, as a `SafeReceived` event; the transaction's value is less than that (derived) | R-4.3, § 2.4 | `arbot transfers -all -in` (event read onchain) | Ethereum block 25289833 |
| 6 | F10, F11: the recipient sent the Safe 21 ERC-20 `Transfer` events of 21 tokens in blocks 25288823 to 25289006; 11 tokens claim `Uniswap V2` (`UNI-V2`) and 10 claim `SushiSwap LP Token` (`SLP`), what the contracts claim | R-4.3 | `arbot transfers -all -in`, `arbot account` | Ethereum block 26539101 |
| 7 | F17: among 34 distinct addresses in the Safe's history, none shares the recipient's first 4 or last 4 hex digits (derived) | R-4.3 | derived | Ethereum block 26539101 |
| 8 | F19, F20: Etherscan lists 10000 transactions and 10000 ERC-20 transfers of the recipient, capped, ending before the Safe's creation, none with the Safe; offchain, not confirmed onchain | § 2.4 | `arbot explorer txs`, `arbot explorer tokentx` (Etherscan) | Ethereum block 26539101 |

## Onchain Evidence for Review

| Evidence | Chain | Transaction |
| --- | --- | --- |
| Transaction proposal | Gnosis Chain | [`0x1fe58949088314a89dd1c85de0c8a8f79be0d95f398a15213dc6e810ac9c2a7b`](https://gnosisscan.io/tx/0x1fe58949088314a89dd1c85de0c8a8f79be0d95f398a15213dc6e810ac9c2a7b) |
| The recipient's native inflow to the Safe | Ethereum Mainnet | [`0x71ec5e2212ad57394749e2cbfbd6f9d5554b24382c1f5579d96de9fb9a530ea0`](https://etherscan.io/tx/0x71ec5e2212ad57394749e2cbfbd6f9d5554b24382c1f5579d96de9fb9a530ea0) |
| The recipient's first token transfer to the Safe | Ethereum Mainnet | [`0x07cbf82b9868faab90bf1475d38e0fce9b61c51a6a56754789a86d4d1e48aae0`](https://etherscan.io/tx/0x07cbf82b9868faab90bf1475d38e0fce9b61c51a6a56754789a86d4d1e48aae0) |

| Account | Chain | Address |
| --- | --- | --- |
| Safe | Ethereum Mainnet | [`0x93a42bdc51bece00a2f31c744fceb4956c4b6f76`](https://etherscan.io/address/0x93a42bdc51bece00a2f31c744fceb4956c4b6f76) |
| Recipient | Ethereum Mainnet | [`0x4a666f96fc8764181194447a7dfdb7d471b301c8`](https://etherscan.io/address/0x4a666f96fc8764181194447a7dfdb7d471b301c8) |

## Precedents

- `0x97e39ea33331013a0d723d686a4a065499382fe3f26abd44c4e9f1bb68c1955f` (insecure): the closest. A recipient the Safe never paid is inside the expected target set through its own transfers into the Safe only if the Safe sends it the same asset it sent in, no more. There the link was USDT and the Safe sent ETH. Here the link and the payment are both native currency, and the payment is smaller, so the test is met.
- `0x4ede043bb8245cf9dea51cdcf844efbf7fc11e9be833257f65eab7c38c248cd5` (secure): applied. A transfer to a recipient the Safe never paid, which sent the Safe more of the same token earlier.
- `0x8b83aa12d81c160fc8f1b2dd5af6e4f8032e61a6b648ff9e2cdb80f6570c3b2d` (secure): applied. A transfer back to a prior counterparty of the same token, no more than it sent in.
- `0x3d837c9edcb8ecb10692732311125853e606f75af1d560f546229546041f5d5f` (secure): applied only by analogy. It returned exactly the native amount sent in, but that ruling also rested on a link to the Safe's owner, which this case doesn't have (judgment 1's note).
- `0x586a2ed7fc5cbbe9043a34fb9d9d81a7f46b66740a84767c8515b782b97cf6eb` (secure): applied. A prior sender, new to the Safe's outgoing history, is weighed on its history with the Safe.
- `0x844fe527e82fbf88b70e05db4c487de8143ca5d3b97e2eca24f6348c4d894434`, `0x9f9b950888156e986d957bdd7d110fa5cfa0cd67af2694c70af4b7cbc2c5d9d8` and `0x12e1aabb531225b4c273d3be11d0e5ed1b6227614ed63eaf5006e494f6083e1b` (each insecure): distinguished. Native payments to codeless non-owners with no established link to the Safe; here the recipient's native inflow is a link.

Partly novel (§ 5.1): no ruling covers a recipient that sent many token transfers, plus a native inflow that is its only same-asset link. **Flag for SafeDAO (§ 5.1):** whether an unsolicited inflow, from a high-volume account, places it inside the expected target set when the Safe later returns part of it.

## Sentinel Votes

The protocol doesn't validate vote reasons (§ 2.14). They decide the disputed rules, not the verdict.

| Sentinel | Vote | Reason | Cited rules |
| --- | --- | --- | --- |
| [`0xc84a0928632382e75c543acced101b9525027362`](https://gnosisscan.io/address/0xc84a0928632382e75c543acced101b9525027362) | DENIED | `R-4.3` | `R-4.3` |
| [`0x101d59dbb8c5e70f45d52634f23800fca4fbe031`](https://gnosisscan.io/address/0x101d59dbb8c5e70f45d52634f23800fca4fbe031) | APPROVED | `` | none |
| [`0x6d081448c04d9ef7cf8ecf54207b1931ecc25312`](https://gnosisscan.io/address/0x6d081448c04d9ef7cf8ecf54207b1931ecc25312) | APPROVED | `` | none |

## Weaknesses and Gaps

- **The link is an unsolicited inflow.** The recipient's own transfers are the only link, and Etherscan shows a high-volume account: 9941 sent transactions in its capped listing. If the Council holds that an unsolicited inflow from such an account can't place a recipient inside the set, the evidence is evenly balanced and § 3.8 makes the transaction `insecure`.
- **G6:** what the 21 inflow tokens are, and whether those transfers were deliberate, wasn't examined beyond their claimed names.
- **Native transfers out of the Safe** aren't listed by `arbot transfers`; the complete execution history shows no payment to the recipient.
- **G4:** public labels and security flags (§ 2.7) weren't checked. **G3:** Etherscan's listings stop before the Safe existed. Standard user behavior (§ 2.9) isn't reported by any command.
- **No conflicts between sources.**

## Recusals

For the Council to complete (§ 5.2).

## Draft Ruling Context

```text
---
precedents: 0x97e39ea33331013a0d723d686a4a065499382fe3f26abd44c4e9f1bb68c1955f, 0x4ede043bb8245cf9dea51cdcf844efbf7fc11e9be833257f65eab7c38c248cd5, 0x8b83aa12d81c160fc8f1b2dd5af6e4f8032e61a6b648ff9e2cdb80f6570c3b2d, 0x3d837c9edcb8ecb10692732311125853e606f75af1d560f546229546041f5d5f, 0x586a2ed7fc5cbbe9043a34fb9d9d81a7f46b66740a84767c8515b782b97cf6eb, 0x844fe527e82fbf88b70e05db4c487de8143ca5d3b97e2eca24f6348c4d894434, 0x9f9b950888156e986d957bdd7d110fa5cfa0cd67af2694c70af4b7cbc2c5d9d8, 0x12e1aabb531225b4c273d3be11d0e5ed1b6227614ed63eaf5006e494f6083e1b
tags: native-transfer, codeless-recipient, prior-inflow, same-asset-return, lp-token-inflows
summary: Native transfer to a codeless account the Safe never paid but that earlier sent it more native currency; the return is less of the same asset; inside the expected target set, secure under R-4.3
---

Safe 0x93a42bdc51bece00a2f31c744fceb4956c4b6f76 on Ethereum Mainnet (chain ID 1), Charter bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre, rule R-4.3. The Safe sends 634348021318319 wei to 0x4a666f96fc8764181194447a7dfdb7d471b301c8, a codeless non-owner that the Safe's complete history never paid. In block 25289833 that account sent the Safe 10000000000000000 wei, logged by the Safe as SafeReceived in transaction 0x71ec5e2212ad57394749e2cbfbd6f9d5554b24382c1f5579d96de9fb9a530ea0. This transaction returns less of the same asset to the account it came from, which meets the same-asset test of 0x97e39ea3… and follows 0x4ede043b… and 0x8b83aa12…. Its 21 LP-token transfers to the Safe are given no weight either way, and nothing in the Safe's history resembles it. The absences against it are not determinative (§ 3.8), so the recipient is inside the expected target set (§ 2.4). 0x844fe527…, 0x9f9b9508… and 0x12e1aabb… are distinguished. Partly novel, flagged for SafeDAO (§ 5.1).
```

## Arbitration Record

- **Directory**: `.msgboard/9de12d44b816/`
- **Classification**: `{"verdict": null}` (unclassified)
- **Charter summary**: copied from `.msgboard/c3f9a39d441f/charter-summary.md`, since `charter.md` is byte-identical (same CID)
- **Rounds**: 1 evidence, 1 oversight (honest), 1 judge
- **Final files**: `case-1.md`, `oversight-1.md`, `judgment-1.md`
- **RPC**: run with the chainlist default Ethereum RPC, because the configured one answered HTTP 429
- **Report check**: `arbot check-report`: no findings (0 errors, 0 warnings)
