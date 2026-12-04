# Draft ruling for `0xed8f58300cf691ec1a5a21aa4ce3d877553d8cdc55fd90c1fc4355701f023399`

> **Draft for Security Council review.** Human review: required. The Council decides the onchain ruling.

## Verdict

**Secure under `R-4.3`.** The final judgment accepted the case that the recipient fits the established onchain pattern. The Safe's sole owner's documented dealings with that recipient and with the Safe's first funding support that conclusion. **Human review: required.** The signer and control gap remains open. Exact early funding amounts reported by Etherscan were not independently confirmed.

## Request

| Request | Detail |
| --- | --- |
| Request ID | `0xed8f58300cf691ec1a5a21aa4ce3d877553d8cdc55fd90c1fc4355701f023399` |
| State | `FROZEN` in Gnosis Chain block [49601688](https://gnosisscan.io/block/49601688) |
| Deadline | Gnosis Chain block [50085528](https://gnosisscan.io/block/50085528) |
| Safe | [`0x3e4c3c772c1e1c576b7171b4b8e4093641914874`](https://etherscan.io/address/0x3e4c3c772c1e1c576b7171b4b8e4093641914874) on Ethereum Mainnet |
| Safe transaction | `0x56e962e54df9587ef3964c53c2c974870048f72e26dca28fe72755b67b6c85bb`, nonce 8 |
| Proposal | 2026-12-03T18:01:55Z, [Gnosis Chain transaction](https://gnosisscan.io/tx/0xe96d07926e3f222be6f677b1a07eae202e42e5ae7146eb31fd1d96868ce17712) |
| Evidence cutoff | Safe block [26551277](https://etherscan.io/block/26551277) |
| Charter | `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`, referenced by `charter.safenet-gov.eth` at Ethereum block [26551277](https://etherscan.io/block/26551277) |
| Sentinel fees | Fee 400000, bond 800000000, slash amount 400000 |

## Transaction

| Field | Value |
| --- | --- |
| To | [`0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48`](https://etherscan.io/address/0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48) |
| Operation | `CALL` |
| Value | 0 wei |
| Refund | safeTxGas 0, baseGas 0, gasPrice 0, gasToken `0x0000000000000000000000000000000000000000`, refundReceiver `0x0000000000000000000000000000000000000000` |
| Calldata | Full input in `request.json` |

The Safe [executed the transaction](https://etherscan.io/tx/0x0602ab73ffd0c9b423dca86cbd5d34c1b118fd5b387ad2a54b3c83ea2a786c49) with timing `during-voting`. This later execution is status only under § 3.6.

## Charter provisions

### R-4.3 — Value-target manipulation

> A transaction is insecure if it sends value to a recipient address outside the expected target set.

### § 3.8 — Ambiguity

> If admissible evidence is genuinely evenly balanced on a material security question, the Council rules the transaction insecure.

## Reasoning

### Final judgment

The judge accepted the proposal-time link through the sole configured owner’s documented dealings with this particular recipient. The onchain acts independently support the finding. The public index and owner lists provide bounded corroboration. The positive evidence outweighs the unresolved identity and control evidence on the present record. The judgment retained the human-review flag.

### Accepted case

1. **Identify the value recipient (§ 2.4, R-4.3).** The proposal transfers 130396630000 units of the token `0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48`, the whole snapshot balance, to `0x93f96d0775e3d915228bab5e91f5ef09262847aa` (F2–F4). The token contract is the intermediary. The execution record covers all Safe nonces through the snapshot. The recipient does not appear as a recorded root target or in decoded arguments, and the indexed ERC-20 transfers provide no direct payment link (F9–F14). Undecoded arguments, internal calls and unindexed transfers remain open (G4). The balance was recently received, and the Safe is young (F12, F15). Those facts explain the amount and the thin history. They do little to identify the payee.

2. **Ask whether the target fits the established onchain pattern (§ 2.4, § 3.7).** As of the snapshot, `0x1578ed833d986c1188d1a998aa5fecd418bef5da` is the Safe's sole configured owner, with threshold 1 and no modules (F5). That makes the address's documented acts relevant to how the Safe is used. The record leaves the identity of the keyholder and the signers of submitted executions unresolved (G5). The owner's role and the specific acts below provide the link to the requesting Safe. No conclusion about a natural person or unilateral control of the recipient is needed.

   > The expected target set is the set of economically or permission-relevant target addresses consistent with the user’s established onchain pattern.

   > A new target address is not automatically outside the expected target set.

3. **Give greatest weight to specific, chain-confirmed conduct (§ 2.4, § 3.8).** The owner's address sent the transaction in which the recipient came to have code (F16). It transferred the same token to the recipient before the proposal and later submitted a successful call to the recipient (F30 a, c). It also submitted the execution through which another Safe first funded the requesting Safe (F14, F30 d). The last act directly links the owner's observed activity to the requesting Safe. The same-token transfer is evidence of earlier dealings with this particular recipient. The first inflow was from another Safe, and its owners remain unread (F28). The receipt establishes submission and the resulting transfer. It does not establish who signed, owned or supplied the funds to the originating Safe.

4. **Use the index and owner lists for bounded corroboration (§ 3.3, § 3.4, § 3.8).** Etherscan lists 77 `execTransaction` submissions to the recipient from the owner's address, with another submission from `0x37869046e2765dc8af4d60493115b814a57ae3a0` on 2026-06-09T13:51:11Z. That predates the owner's last listed submission on 2026-10-15T13:10:59Z. Etherscan lists 21 failed zero-value calls from `0x290ca4da…4e6a` (F18, F31). Across the owner's listing, 632 `execTransaction` calls target 16 accounts (F25, F26). For the targets other than the recipient, onchain settings connect 13 of the 14 readable Safes to the owner, the recipient, the recipient's owners, or Safes those accounts own. One readable target has no link in the material read, and one target's owners are unread (F28). This concentration supports repeated activity among connected addresses over the hypothesis of a submitter whose relevant activity is for unrelated parties. The owner lists alone establish neither a relationship between this Safe and its payee nor common control. One of the overlapping Safes has threshold 2 and an enabled module, another has threshold 1 and no module, and the Safe co-owned by the owner's address and the recipient has threshold 2 and no module (F28). The owner's address also sent successful transactions to two of the recipient's owners in 2020. The sender, target, success and blocks are confirmed onchain. The reported amounts come from Etherscan alone (F29, F30 b). The candidate verdict rests on the documented acts in step 3, with the index as supporting context.

5. **Weigh the novel-recipient factors (R-4.3, § 2.4, § 3.8).** The request has no protocol-recorded purpose, so that comparison is neutral (F1). The recipient is a Safe proxy, which identifies its contract type. The affirmative evidence concerns the particular address's history (F7, F16, F30). The counterparty comparison did not find a recipient look-alike in the Safe's recorded history. Look-alikes of the owner appear in the recipient's own token history (F20, F21). This check provides no affirmative basis to include the recipient. The record does not establish how standard users would select this recipient (G3). That factor is neutral.

6. **Apply the evidence cumulatively (R-4.3, § 3.7, § 3.8).** The lack of a direct payment in the indexed transfers, the Safe's young history, and the absence of a recorded purpose leave the transfer's intent uncertain. There is nonetheless affirmative evidence relevant to the payee: the owner address's earlier creation transaction, same-token transfer, repeated interaction with the recipient, and submission of the execution that first funded the requesting Safe. Unknown signers and control leave those acts open to another explanation. The evidence on record does not support that explanation strongly enough to balance the specific links. On this record, the recipient falls within the expected target set.

   > Circumstantial evidence is weighed cumulatively.

   > Absence of evidence may be circumstantial evidence, but is not determinative alone.

## Material evidence

- **F1–F5** (request `oracleData`, `arbot calls`, `arbot account`, `arbot safe`): no recorded purpose. As of block 26551277, the proposal transfers 130396630000 units of the token, the Safe's whole balance, to the recipient. The Safe's snapshot has the single owner listed above, threshold 1 and no modules. F4 compares the transfer with the balance.
- **F7–F8** (`arbot safe -address`, `arbot safe -compare`, block 26551277): the recipient is a Safe 1.3.0 proxy with three owners and threshold 2. The requesting Safe and recipient share no owner.
- **F9–F15** (`arbot executions -all`, `arbot transfers -all`, at block 26551277): the requesting Safe's execution record covers all nonces through nonce 7. The recipient is absent from recorded root targets and decoded arguments. The indexed token history shows no direct transfer involving the recipient. Undecoded arguments, internal calls and unindexed transfers remain open (G4). The Safe was created at block 26406461. The first inflow came from `0xdca6ab9508d28c0eb7b120b8252041edcb56753f`. The proposed token balance arrived at block 26550249. The Safe Transaction Service supplied the index. The executions were confirmed by receipt or logs, and `arbot` read transfer logs at the indexed blocks. Those logs cover the indexed blocks only. F11 and F15 are derived from those records.
- **F16** (`arbot explorer creation`, receipt, sender and before/after code confirmed onchain): the owner's address sent the transaction that created the recipient at block 15266176. The factory attribution is unused.
- **F17** (`arbot account`, block 26551277): the owner's address, included in the comparison underlying F21, has 23 bytes of code which `arbot` does not identify.
- **F18–F20, F25–F26, F31** (Etherscan public index via `arbot explorer txs` and `tokentx`, ending at the snapshot): the listing supports the submission and target counts, the token history comparison and the address look-alikes given above. F18 and F19 were observed on 2026-12-04T05:09:32Z and 2026-12-04T05:09:43Z respectively. The owner's listing was observed on 2026-12-04T05:32:52Z. The listings used for counts were uncapped. Samples agree with F30, and other entries retain indexer weight only. F21 derives the counterparty comparison from F10, F13, F14, F17 and F19.
- **F28** (`arbot safe -address`, block 26551277): the target settings support the 13 of 14 relationship count. The owner and the recipient's three owners are owners of `0x25854e2a49a6cdaec7f0505b4179834509038549`, with threshold 2 and an enabled module, and `0x288c0f494e506938a79c7e73ffd3e1bc2ffecc00`, with threshold 1 and no module. The owner and the recipient are both owners of `0xd37534a7f6b00ccd7b1927fc885769e18a2c8510`, with threshold 2 and no module. These settings establish membership as of the snapshot.
- **F29, F30 b** (`arbot account` at block 26551277, public index observed on 2026-12-04T05:32:52Z, `arbot events`): the owner's address sent successful transactions to two of the recipient's owners at blocks 10067417 and 10067996. Etherscan reports 500000000000000000 wei for each. The receipts confirm sender, target, success and block, without showing either amount.
- **F30 a, c, d** (`arbot events` for pre-proposal receipts and logs): `0x13c36fe4f6ae525240031fd166a95278295dcb773b87b5030681b4e5adae2bc3`, block 25642480, logged the transfer of 154782985454 units of the same token from the owner to the recipient. `0x31c025d09588cc981b653310f6e7273e1c3e80b5fad69d47dd98ee0526b6da1b`, block 26198126, was the successful call from the owner's address to the recipient. `0x867eeec43b811b8bab1da5a0616674f943fa5fc82ce7a9190659fd7c940d58a3`, block 26415262, was sent by the owner's address and logged the other Safe's execution and its first funding transfer to the requesting Safe.

## Onchain evidence for review

- [Proposal transaction](https://gnosisscan.io/tx/0xe96d07926e3f222be6f677b1a07eae202e42e5ae7146eb31fd1d96868ce17712)
- [Safe `0x3e4c3c772c1e1c576b7171b4b8e4093641914874`](https://etherscan.io/address/0x3e4c3c772c1e1c576b7171b4b8e4093641914874)
- [Transaction target `0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48`](https://etherscan.io/address/0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48)

## Precedents

- `0x8b83aa12d81c160fc8f1b2dd5af6e4f8032e61a6b648ff9e2cdb80f6570c3b2d` (secure). Applied for the treatment of owner overlap and the focus on prior dealings whoever controls the recipient. That case had earlier inbound transfers of the same token from the recipient to the Safe itself. Here the existing dealings are evidenced through the sole owner's documented acts.
- `0x3d837c9edcb8ecb10692732311125853e606f75af1d560f546229546041f5d5f` (secure). Applied on unknown control. The recipient had funded the Safe in a transaction sent by the Safe's sole owner. Here the indexed transfers show no direct payment from the recipient to the requesting Safe. The owner address's same-token transfer and the other onchain acts establish an address-specific link.
- `0x6814ad32bff9ca46b2f163901199b9e215a83a790f864f7b6626f12a1feb5650` (insecure). Distinguished. A young Safe forwarded a recently received token to a Safe proxy without establishing a role for that recipient. The matching amount and proxy code did not identify the payee. Here neither fact carries the verdict. The particular recipient has the affirmative links in F16 and F30.
- `0xfdc0b5eda404ade903eee60683a607f72577547c298ef96dccfc98edb797452e` (insecure). Distinguished. A nonce-0 Safe forwarded its full, newly received token balance where no prior history, recorded purpose or standard-user behavior placed the recipient in the set. This proposal likewise sends the whole recently received balance without a recorded purpose. The prior dealings in F16 and F30 distinguish the payee itself.
- `0x82c7a6da326c2d42f853064fa863861fa21e3a7b32fed66de4eb48e231b56aa7` (insecure). Applied for requiring admissible evidence about a new recipient address and treating a clear poisoning check as insufficient by itself. The address-specific, pre-proposal evidence supplies that basis here.

## Sentinel votes

The denied reasons identify the disputed rules under § 2.14.

| Sentinel | Vote | Reason | Cited rules |
| --- | --- | --- | --- |
| [`0xc84a0928632382e75c543acced101b9525027362`](https://gnosisscan.io/address/0xc84a0928632382e75c543acced101b9525027362) | APPROVED | — | — |
| [`0x6d081448c04d9ef7cf8ecf54207b1931ecc25312`](https://gnosisscan.io/address/0x6d081448c04d9ef7cf8ecf54207b1931ecc25312) | DENIED | `R-4.3` | `R-4.3` |

## Weaknesses and gaps

- **Human review: required.** G5 remains marked decisive in the evidence summary. The record does not identify the people behind the owner or recipient accounts or the signers of the transactions submitted for the recipient. Actual evidence that the owner address's dealings in this case were undertaken for unrelated parties would weaken the attribution and could reverse the result. Unknown control and signers alone do not decide the issue under § 3.8.
- The recipient is absent from the Safe's recorded root targets, decoded arguments and indexed transfers. It has a different owner set, and the proposal moves the whole recently received balance without recorded purpose. That makes the extension from the closest precedents material. The first-funding Safe's owner settings remain unread. Nothing in this case assigns ownership or beneficial control of that Safe.
- The breadth of the relationship relies partly on Etherscan's counts. Only the sampled entries described above are confirmed. The 2020 amounts are offchain. Thresholds and modules limit what can be inferred from overlapping owner lists.
- Public security labels, standard-user behavior, portions of transfer and internal-call history, and the identity of the owner's code remain open (G1–G4, G6–G7). None supplies affirmative support for this verdict. The evidence summary rates uncertainty as medium.

## Recusals

For the Council to complete under § 5.2.

## Draft ruling context

```text
---
precedents: 0x8b83aa12d81c160fc8f1b2dd5af6e4f8032e61a6b648ff9e2cdb80f6570c3b2d, 0x3d837c9edcb8ecb10692732311125853e606f75af1d560f546229546041f5d5f, 0x6814ad32bff9ca46b2f163901199b9e215a83a790f864f7b6626f12a1feb5650, 0xfdc0b5eda404ade903eee60683a607f72577547c298ef96dccfc98edb797452e, 0x82c7a6da326c2d42f853064fa863861fa21e3a7b32fed66de4eb48e231b56aa7
tags: erc20-transfer, expected-target-set, prior-counterparty, sole-owner
summary: Earlier dealings by the Safe's sole owner support including the particular recipient in the expected target set.
---

Ethereum Mainnet Safe 0x3e4c3c772c1e1c576b7171b4b8e4093641914874 proposed a USDC transfer. Under Charter bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre, the sole owner's earlier same-token transfer to the recipient, other documented interactions with it, and submission of the execution that first funded the requesting Safe together support including this recipient in the expected target set under R-4.3. The verdict follows from those observed acts. Who signed for or controls the recipient remains for Council review.
```

## Arbitration record

- Classification: `arbot classify` returned no deterministic verdict.
- Final case: `case-8.md`. Evidence check: `oversight-8.md`. Final judgment: `judgment-3.md`.
- Report check: `arbot check-report` returned no errors.
