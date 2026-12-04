# Draft Ruling: Request 230c37121788

> **Draft for Security Council review.** This report was drafted by `arbot` and its agents. It is not a ruling, and nothing has been submitted onchain. The Council reviews it and rules through the Arbitrator Safe.

## Verdict

**`secure`** under `R-4.3`, the only disputed rule

- **Decided by**: the `prosecutor`'s case 5, accepted by the `judge` in round 2 (`judgment-2.md`)
- **Reason**: The recipient `0x3aae4bbdab7b385d60569a58618893d5e879c259` is new to the Safe. But the Safe's founding owner `0x4064d147e8e2e0a9da9a2558f3f7d12162f1c700` created it, in the same block as the Safe, with itself as the only owner. That owner still holds it with threshold 1, and its two other owners, both owners of the Safe, were added in transactions that owner sent. That is evidence about this address placing it in the user's own onchain pattern (§ 2.4), which outweighs the absences against it, so the evidence isn't evenly balanced (§ 3.8). The ruling narrows `0x8b83aa12…` under § 6.4 (see Reasoning, step 4). It is a close case.
- **Human review**: not flagged. Evidence uncertainty: `medium`, because R-4.3 is principle-based and needs a judgment on the facts; no open gap is decisive.
- **Onchain action**: `resolveDispute(0x230c371217887198ab4122fad0a70b02b95f52d57a392c2606b5e202622fcb8b, true, context)`, by Gnosis Chain block [50084048](https://gnosisscan.io/block/50084048)

## Request

|  |  |
| --- | --- |
| Request ID | `0x230c371217887198ab4122fad0a70b02b95f52d57a392c2606b5e202622fcb8b` |
| State | `FROZEN`, frozen in Gnosis Chain block [49600208](https://gnosisscan.io/block/49600208) |
| Deadline | Gnosis Chain block [50084048](https://gnosisscan.io/block/50084048), after which the arbitration can time out |
| Safe | [`0x6444b311593b9e976847a66bd07e2648fd7a6481`](https://etherscan.io/address/0x6444b311593b9e976847a66bd07e2648fd7a6481) on Ethereum Mainnet (chain ID 1), a Safe 1.4.1, 4 owners, threshold 2 |
| Safe tx hash | `0xffb3257c233a5ea9fa22b215495991189674b5aa166b576f9f713c34a5b8b047`, nonce 7 |
| Proposed | 2026-12-03T15:56:55Z, in Gnosis Chain transaction [`0xdd46c24e4443714046cf166c29b77276f49819e772646eec7b55971df3ba5909`](https://gnosisscan.io/tx/0xdd46c24e4443714046cf166c29b77276f49819e772646eec7b55971df3ba5909) (Gnosis Chain block [49600201](https://gnosisscan.io/block/49600201)) |
| Evidence as of | Ethereum Mainnet block [26550652](https://etherscan.io/block/26550652) (2026-12-03T15:56:47Z), both the Safe block and the Ethereum block |
| Charter version | `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`, referenced by `charter.safenet-gov.eth` at Ethereum Mainnet block 26550652 (§ 2.12) |
| Sentinel votes | 1 approve, 1 deny, 0 unrevealed |
| Disputed rules | `R-4.3`, the only rule this ruling considers |
| Sentinel fee | 400000 of USDC.e (6 decimals, [`0x2a22…76f0`](https://gnosisscan.io/address/0x2a22f9c3b484c3629090feed35f17ff8f88f76f0)), bond 800000000, slash amount 400000 per sentinel |

**Status (not evidence, § 3.6).** The Safe executed this transaction in Ethereum block 26550653, during voting. The ruling doesn't use it.

## Transaction

| Field | Value |
| --- | --- |
| To | [`0xdac17f958d2ee523a2206206994597c13d831ec7`](https://etherscan.io/address/0xdac17f958d2ee523a2206206994597c13d831ec7), a token that claims `Tether USD` (`USDT`), 6 decimals |
| Value | 0 wei |
| Operation | `CALL` |
| Data | `transfer(0x3aae4bbdab7b385d60569a58618893d5e879c259, 61650000)` |
| Refund | safeTxGas 0, baseGas 0, gasPrice 0, gasToken `0x0000000000000000000000000000000000000000`, refundReceiver `0x0000000000000000000000000000000000000000` |

The amount leaves 80 smallest units of the Safe's balance of 61650080.

## Charter Provisions

### `R-4.3`: Value-target manipulation

> A transaction is insecure if it sends value to a recipient address outside the expected target set.

The recipient is novel to the Safe; the question is whether evidence about it places it inside the set.

### § 2.4: Expected target set

> The expected target set is the set of economically or permission-relevant target addresses consistent with the user’s established onchain pattern.

> A new target address is not automatically outside the expected target set.

The recipient's creation and owner history are prior transactions of the keys that founded and operate the Safe.

### § 3.8: Ambiguity

> Circumstantial evidence is weighed cumulatively.

> Absence of evidence may be circumstantial evidence, but is not determinative alone.

> If admissible evidence is genuinely evenly balanced on a material security question, the Council rules the transaction insecure.

What counts against the recipient is mostly absences; the evidence for it is onchain and specific to the address.

### § 6.4: Distinguishing precedent

> the later case is materially distinguishable from the earlier ruling.

Applied to `0x8b83aa12…`, as step 4 explains.

## Reasoning

1. **The recipient is novel.** The Safe's 7 executions, nonces 0 to 6, complete and re-verified by oversight, never pay or name it. It never sent the Safe anything, and the proposal records no purpose. No prior payment, inflow or recorded purpose places it inside the set. (§ 2.4, § 2.11; evidence 1, 2, 3)
2. **Created by the Safe's founding owner, as its only owner.** `0x4064…c700` created the Safe and the recipient in block 25488428 through the same factory, confirmed onchain. At creation, each had that key as its only owner, threshold 1. (§ 2.4; evidence 4, 5)
3. **The owner history.** At `safeBlock` the recipient has three owners, all owners of the Safe, threshold 1, no module. The two added owners came in two `AddedOwner` executions in July 2026, both sent by the founding key. The first needed its signature (derived, from the creation settings and the Safe signature rule). The signer of the second is not shown. No `RemovedOwner` or `ChangedThreshold` appears. (§ 2.4; evidence 5, 6, 7)
4. **`0x8b83aa12…` narrowed under § 6.4.** That ruling gave shared owners no weight: "shared owners, with threshold 1, a module, or hidden owners, don't show a relation". Its recipient was already inside the set on an inflow, so the remark didn't decide it. This ruling reads that remark as covering a bare match of two owner lists, not a recipient whose owner list was set up from creation by the Safe's founding key; the ruling's text doesn't state that limit, so this is a narrowing by this ruling. Each circumstance it names is answered here: threshold 1 is the recipient's threshold since creation; there is no module; and there are no hidden owners, since the list is read from storage and its changes are logged. (§ 6.4; evidence 5, 6, 7)
5. **This is prior transaction history of the user.** § 2.4 counts prior transaction history on the relevant network. The creation and owner additions were made by the Safe's founding key, so they belong to the user's history. `0x82c7a6da…` says the evidence that places a new address inside the set "includes" the kinds it names, so its list doesn't exclude this. `0x298149bb…`, where an owner of the Safe was inside the set, and `0x0a3fa617…`, a child Safe created and funded by its parent, are analogies only; this case is weaker than both. (§ 2.4, § 5.1)
6. **The factors.** No recorded purpose (factor a, absence). No address-poisoning resemblance: neutral, as `0x82c7a6da…` requires (factor b). No data on standard user behavior; the user's own pattern is the measure (factor c, § 2.9). (R-4.3; evidence 1, 8)
7. **The balance.** For the recipient: one creation by the founding key, its sole ownership at creation, its continued ownership at threshold 1, and an owner list made up entirely of Safe owners. Against: no prior payment, no inflow, no purpose (absences, not determinative alone); all but 80 units of the balance; and a lower quorum (1 of 3, against the Safe's 2 of 4), which bears on the destination's security, not on whether it belongs to the user. Nothing in the record points to a stranger. The evidence outweighs the adverse facts by a small margin, so it isn't evenly balanced, and the transaction passes R-4.3. (§ 3.7, § 3.8)

## Material Evidence

| # | Fact | Bears on | Source | As of |
| --- | --- | --- | --- | --- |
| 1 | `oracleData` is `0x`; the call is `transfer` of 61650000 to the recipient, leaving 80 of 61650080 (F1, F3, F4, F5) | R-4.3, § 2.11 | request file, `arbot calls`, `arbot account` | Ethereum block 26550652 |
| 2 | The Safe's executions are nonces 0 to 6, complete; none involves the recipient. Safe Transaction Service observed 2026-12-04T05:07:27Z; each execution confirmed against the Safe's logs, and oversight re-verified (F12, F13) | § 2.4 | `arbot executions -all -calls -abi` | Ethereum block 26550652 |
| 3 | No ERC-20 transfer between the Safe and the recipient in either direction; no native inflow (F14, F15, F16) | § 2.4 | `arbot transfers -all`, `-in` | Ethereum block 26550652 |
| 4 | The recipient (tx `0x9a68e351b3ffc73ca0f327723376e9df9bf4dda57f488cbe73b97429804dcbbb`) and the Safe (tx `0x40419394bebc9387b99037f1b3d9e918afae5f33ce0c389bb76a6e04474f4e48`) were created in block 25488428 (2026-07-08T14:24:47Z) by `0x4064…c700`, each logging `ProxyCreation` from factory `0x4e1dcf7ad4e460cfd30791ccc4f9c8a4f820ec67` (F9, F10, F27) | § 2.4 | `arbot explorer creation`, `arbot events` | Ethereum block 25488428 |
| 5 | At creation, the recipient and the Safe each had `0x4064…c700` as only owner, threshold 1, no modules (F28, F29) | § 2.4, § 6.4 | `arbot safe -compare -at 25488428` | Ethereum block 25488428 |
| 6 | At `safeBlock` the recipient is a Safe with owners `0x91caed4e67922a96696db416c14a2144b52a77ab`, `0x0572e43e9d65ce6973cd2941b052d0f1a928dd30`, `0x4064d147e8e2e0a9da9a2558f3f7d12162f1c700`, all owners of the Safe, threshold 1, nonce 18, no modules; the Safe's fourth owner `0x6ac001162cddfe79d76f86b1bc5bf342bbc230e7` is not its owner (F7, F8) | § 2.4, § 6.4 | `arbot safe -address`, `-compare` | Ethereum block 26550652 |
| 7 | `AddedOwner(0x0572…dd30)` in block 25544660 (tx `0x3638ac64daa1cdae627873ba6a919aef2fd112cd6977bb13ffd5a2c6f1a01349`) and `AddedOwner(0x91ca…77ab)` in block 25546196 (tx `0x260d24778949cabd94c540ce3eced5cc46efb940b150ecf5db3445396923a9fa`), both sent by `0x4064…c700`; no `RemovedOwner` or `ChangedThreshold` in the 18 executions Etherscan lists, observed 2026-12-04T05:36:40Z, receipts read onchain (F30, F32) | § 2.4, § 6.4 | `arbot explorer txs`, `arbot events` | Ethereum block 26550652 |
| 8 | No prefix or suffix of 2 or more hex digits shared with any address of the Safe's history; no fake token has the Safe as sender (F20, F21) | R-4.3 (b) | derived | Ethereum block 26550652 |

## Onchain Evidence for Review

| Evidence | Chain | Transaction |
| --- | --- | --- |
| Transaction proposal | Gnosis Chain | [`0xdd46c24e4443714046cf166c29b77276f49819e772646eec7b55971df3ba5909`](https://gnosisscan.io/tx/0xdd46c24e4443714046cf166c29b77276f49819e772646eec7b55971df3ba5909) |
| Recipient's creation | Ethereum Mainnet | [`0x9a68e351b3ffc73ca0f327723376e9df9bf4dda57f488cbe73b97429804dcbbb`](https://etherscan.io/tx/0x9a68e351b3ffc73ca0f327723376e9df9bf4dda57f488cbe73b97429804dcbbb) |
| Safe's creation | Ethereum Mainnet | [`0x40419394bebc9387b99037f1b3d9e918afae5f33ce0c389bb76a6e04474f4e48`](https://etherscan.io/tx/0x40419394bebc9387b99037f1b3d9e918afae5f33ce0c389bb76a6e04474f4e48) |
| First owner addition | Ethereum Mainnet | [`0x3638ac64daa1cdae627873ba6a919aef2fd112cd6977bb13ffd5a2c6f1a01349`](https://etherscan.io/tx/0x3638ac64daa1cdae627873ba6a919aef2fd112cd6977bb13ffd5a2c6f1a01349) |
| Second owner addition | Ethereum Mainnet | [`0x260d24778949cabd94c540ce3eced5cc46efb940b150ecf5db3445396923a9fa`](https://etherscan.io/tx/0x260d24778949cabd94c540ce3eced5cc46efb940b150ecf5db3445396923a9fa) |

| Account | Chain | Address |
| --- | --- | --- |
| Safe | Ethereum Mainnet | [`0x6444b311593b9e976847a66bd07e2648fd7a6481`](https://etherscan.io/address/0x6444b311593b9e976847a66bd07e2648fd7a6481) |
| Recipient | Ethereum Mainnet | [`0x3aae4bbdab7b385d60569a58618893d5e879c259`](https://etherscan.io/address/0x3aae4bbdab7b385d60569a58618893d5e879c259) |
| Founding owner | Ethereum Mainnet | [`0x4064d147e8e2e0a9da9a2558f3f7d12162f1c700`](https://etherscan.io/address/0x4064d147e8e2e0a9da9a2558f3f7d12162f1c700) |

## Precedents

- `0x8b83aa12d81c160fc8f1b2dd5af6e4f8032e61a6b648ff9e2cdb80f6570c3b2d` (secure): narrowed under § 6.4. Its no-weight remark on shared owners is read as covering a bare match of owner lists, not an owner list set up from creation by the Safe's founding key. This is a narrowing, not the ruling's text.
- `0x82c7a6da326c2d42f853064fa863861fa21e3a7b32fed66de4eb48e231b56aa7` (insecure): applied. A novel recipient needs evidence about that address, and the Safe's behavior toward other accounts isn't such evidence; its list of such evidence "includes" the kinds it names.
- `0x298149bb3e95eb950dfb281185f338dcf91f1d3585ad9c6ec22ace33b668c7e3` (secure): analogy only. Its payee was an owner of the Safe; this recipient is not.
- `0x0a3fa61708e054883ba28fcd115b083964c243bd02840d8798c770cbd06aea58` (secure): analogy only, a child Safe its parent created and funded; this case is weaker.
- `0x6814ad32bff9ca46b2f163901199b9e215a83a790f864f7b6626f12a1feb5650` (insecure), `0xfdc0b5eda404ade903eee60683a607f72577547c298ef96dccfc98edb797452e` (insecure), `0xe7f55a3d7ae76f57dea242e5c81a2b5ba38a949963f2368aac163e748c9295c2` (insecure) and `0x844fe527e82fbf88b70e05db4c487de8143ca5d3b97e2eca24f6348c4d894434` (insecure): distinguished. Nothing linked their recipients to the Safe; here the creation and owner history do.
- `0x586a2ed7fc5cbbe9043a34fb9d9d81a7f46b66740a84767c8515b782b97cf6eb` (secure): distinguished. Its recipient had sent the Safe funds.

**Novel fact pattern, flagged for SafeDAO (§ 5.1):** a recipient that the Safe's founding owner created as its only owner, whose other owners are Safe owners added in that owner's transactions, with no transfer between it and the Safe. SafeDAO is asked whether R-4.3 treats accounts that the Safe's own owners created and exclusively control as inside the expected target set, and whether shared owners with a known history carry weight despite `0x8b83aa12…`.

## Sentinel Votes

Their reasons decide the disputed rules, but they aren't evidence (§ 2.14).

| Sentinel | Vote | Reason | Cited rules |
| --- | --- | --- | --- |
| [`0xc84a0928632382e75c543acced101b9525027362`](https://gnosisscan.io/address/0xc84a0928632382e75c543acced101b9525027362) (BlockSec) | APPROVED | `` | none |
| [`0x6d081448c04d9ef7cf8ecf54207b1931ecc25312`](https://gnosisscan.io/address/0x6d081448c04d9ef7cf8ecf54207b1931ecc25312) (Candide) | DENIED | `R-4.3` | `R-4.3` |

## Weaknesses and Gaps

- **Close case.** If the Council reads `0x82c7a6da…`'s list as the only way in, or holds the creation link and owner history only evenly balance the evidence, the ruling is `insecure` under § 3.8.
- **The narrowing of `0x8b83aa12…` may be declined.** If shared owners at threshold 1 carry no weight even with a known history, only the creation link remains, five months before the proposal.
- **Signers not shown.** The first owner addition needed the founding key's signature (derived, from protocol rules); who signed the second isn't shown. Who holds the three keys, and why, is unknown (G5).
- **Lower quorum.** One compromised key among the recipient's three would control it, against the Safe's 2 of 4; the Safe's fourth owner has no key on it.
- **Offchain parts.** The list of the recipient's 18 executions is Etherscan's (G8); executions by modules and internal calls aren't covered. Its other listings are Etherscan's and are given no weight for the link (G4).
- **Not checked:** standard user behavior and public labels or flags (§ 2.7, G1); the recipient's fallback handler is unidentified.

## Recusals

For the Council to complete (§ 5.2).

## Draft Ruling Context

```text
---
precedents: 0x8b83aa12d81c160fc8f1b2dd5af6e4f8032e61a6b648ff9e2cdb80f6570c3b2d, 0x82c7a6da326c2d42f853064fa863861fa21e3a7b32fed66de4eb48e231b56aa7, 0x298149bb3e95eb950dfb281185f338dcf91f1d3585ad9c6ec22ace33b668c7e3, 0x0a3fa61708e054883ba28fcd115b083964c243bd02840d8798c770cbd06aea58, 0x6814ad32bff9ca46b2f163901199b9e215a83a790f864f7b6626f12a1feb5650, 0xfdc0b5eda404ade903eee60683a607f72577547c298ef96dccfc98edb797452e
tags: erc20-transfer, usdt, novel-recipient, recipient-created-by-safe-owner, shared-owners-with-history, whole-balance, precedent-narrowed
summary: USDT sent to a Safe the Safe's founding owner created as its only owner and whose added owners are all Safe owners; inside the set, secure under R-4.3, narrowing 0x8b83aa12
---

Safe 0x6444b311593b9e976847a66bd07e2648fd7a6481 on Ethereum Mainnet (chain ID 1), Charter bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre, rule R-4.3. The Safe transfers 61650000 USDT to 0x3aae4bbdab7b385d60569a58618893d5e879c259, which it never paid before. That recipient was created in block 25488428, the Safe's own creation block, by the Safe's founding owner 0x4064d147e8e2e0a9da9a2558f3f7d12162f1c700, with that key as its only owner; it still holds it at threshold 1, and the two other owners, both owners of the Safe, were added in transactions that key sent. This is prior transaction history of the user that places the recipient in the expected target set (§ 2.4); the absences against it are not determinative alone, and the evidence is not evenly balanced (§ 3.8). The Council narrows 0x8b83aa12… under § 6.4: its no-weight remark covers a bare match of owner lists, not an owner list set up from creation by the Safe's founding key. Novel fact pattern, flagged for SafeDAO (§ 5.1).
```

## Arbitration Record

- **Directory**: `.msgboard/230c37121788/`
- **Classification**: `{"verdict": null}` (unclassified)
- **Rounds**: 2 evidence, 5 oversight (`oversight-3.md` was an orchestrator diff check), 2 judge
- **Final files**: `case-5.md`, `oversight-5.md`, `judgment-2.md`
- **Report check**: `arbot check-report`: no findings (0 errors, 0 warnings)
