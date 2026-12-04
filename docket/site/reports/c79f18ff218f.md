# Draft Ruling: Request c79f18ff218f

> **Draft for Security Council review.** This report was drafted by `arbot` and its agents. It is not a ruling, and nothing has been submitted onchain. The Council reviews it and rules through the Arbitrator Safe.

## Verdict

**`insecure`** under `R-4.3`, the only disputed rule

- **Decided by**: the `prosecutor`'s case 6, accepted by the `judge` in round 3, the last allowed (`judgment-3.md`)
- **Reason**: The Safe's monthly WETH distribution pays three established payees, which are inside the expected target set by direct prior history. It also pays 6855805466306824358 of WETH, 3% of the total, to `0x7750d037011dd06a450ae236432cfc3830d3777d`, which none of the Safe's 71 earlier executions ever paid, approved or called. No evidence about that address places it inside the set: no transfer with the Safe, no recorded purpose, and no public attributable source (§ 2.4, following `0x82c7a6da…`). The 3% plus 1% matching the earlier 4% line shows how much is sent, not who receives it (`0x6814ad32…`). In the alternative, the evidence is at best evenly balanced, which § 3.8 rules insecure.
- **Human review**: required. The evidence summary's `humanReviewReasons`:
  - R-4.3 is principle-based, and the facts about the one novel recipient leave a judgment to the Council.
  - Public security flags and labels on the recipients are not checked (G5).
  - The Safe's outgoing transfer listing and executions by modules are not listed (G1); the Safe Transaction Service's quota for that endpoint was exceeded.
  - `arbot` cannot read the owners of `0x70a0a7be87deb51e1fab16d4f2bf00be1510e476` (`unknown-singleton`, G4), and the source of the balance of `0x7750…` is unknown (G2). The Council can check the owners of `0x70a0…` by hand (see Weaknesses).

  Evidence uncertainty: `medium`. The `detective` suggested no verdict.
- **Onchain action**: `resolveDispute(0xc79f18ff218f4a12a8144c7ef86e50a964798d27ff17ab114ccbf06c6d10ba2a, false, context)`, by Gnosis Chain block [50081450](https://gnosisscan.io/block/50081450)

## Request

|  |  |
| --- | --- |
| Request ID | `0xc79f18ff218f4a12a8144c7ef86e50a964798d27ff17ab114ccbf06c6d10ba2a` |
| State | `FROZEN`, frozen in Gnosis Chain block [49597610](https://gnosisscan.io/block/49597610) |
| Deadline | Gnosis Chain block [50081450](https://gnosisscan.io/block/50081450), after which the arbitration can time out |
| Safe | [`0xba1951df0c0a52af23857c5ab48b4c43a57e7ed1`](https://etherscan.io/address/0xba1951df0c0a52af23857c5ab48b4c43a57e7ed1) on Ethereum Mainnet (chain ID 1), a Safe 1.3.0 proxy, 5 owners, threshold 3 |
| Safe tx hash | `0x9cdc81ecaffafdc2e95b07ed0f3fdf6fb99b0d6a4b3b47222e9e0f83434d0b95`, nonce 72 |
| Proposed | 2026-12-03T12:16:35Z, in Gnosis Chain transaction [`0x959d2f45dad4b2442ad1e9a5707cb7c7c74379585d888853e683538381095f98`](https://gnosisscan.io/tx/0x959d2f45dad4b2442ad1e9a5707cb7c7c74379585d888853e683538381095f98) (Gnosis Chain block [49597603](https://gnosisscan.io/block/49597603)) |
| Evidence as of | Ethereum Mainnet block [26549554](https://etherscan.io/block/26549554) (2026-12-03T12:16:23Z), both the Safe block and the Ethereum block |
| Charter version | `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`, referenced by `charter.safenet-gov.eth` at Ethereum Mainnet block 26549554 (§ 2.12) |
| Sentinel votes | 1 approve, 1 deny, 0 unrevealed |
| Disputed rules | `R-4.3`, the only rule this ruling considers |
| Sentinel fee | 400000 of USDC.e (6 decimals, [`0x2a22…76f0`](https://gnosisscan.io/address/0x2a22f9c3b484c3629090feed35f17ff8f88f76f0)), bond 800000000, slash amount 400000 per sentinel |

**Status (not evidence, § 3.6).** The Safe Transaction Service names an execution of this transaction in Ethereum block 26549683, after the freeze. The ruling doesn't use it.

## Transaction

| Field | Value |
| --- | --- |
| To | [`0x40a2accbd92bca938b02010e17a5b8929b49130d`](https://etherscan.io/address/0x40a2accbd92bca938b02010e17a5b8929b49130d) (MultiSendCallOnly 1.3.0) |
| Value | 0 wei |
| Operation | `DELEGATECALL` |
| Data | `0x8d80ff0a…`, a `multiSend` batch, as `arbot calls` decodes it below |
| Refund | safeTxGas 0, baseGas 0, gasPrice 0, gasToken `0x0000000000000000000000000000000000000000`, refundReceiver `0x0000000000000000000000000000000000000000` |

The batch makes seven calls to WETH [`0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2`](https://etherscan.io/address/0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2), with no refund call:

| # | Value | Function | Recipient | Amount | Share (derived) |
| --- | --- | --- | --- | --- | --- |
| 1 | 228526848876894145286 wei | `deposit()` | - | - | - |
| 2 | 0 | `transfer` | [`0x7bee381d8ea5ae16459bccd06ee5600bd0f1e86f`](https://etherscan.io/address/0x7bee381d8ea5ae16459bccd06ee5600bd0f1e86f) | 98784164389697429138 | about 43.23% |
| 3 | 0 | `transfer` | [`0x70a0a7be87deb51e1fab16d4f2bf00be1510e476`](https://etherscan.io/address/0x70a0a7be87deb51e1fab16d4f2bf00be1510e476) | 49758287380283765296 | about 21.77% |
| 4 | 0 | `transfer` | `0x70a0…e476` | 68558054663068243590 | 30.00% |
| 5 | 0 | `transfer` | [`0x7750d037011dd06a450ae236432cfc3830d3777d`](https://etherscan.io/address/0x7750d037011dd06a450ae236432cfc3830d3777d), **novel** | 6855805466306824358 | 3.00% |
| 6 | 0 | `transfer` | `0x70a0…e476` | 2285268488768941452 | 1.00% |
| 7 | 0 | `transfer` | [`0xf3a7142e23f58a98058891c39bb79f8fa4069715`](https://etherscan.io/address/0xf3a7142e23f58a98058891c39bb79f8fa4069715) | 2285268488768941452 | 1.00% |

The six transfers sum to the deposit (F7).

## Charter Provisions

### `R-4.3`: Value-target manipulation

> A transaction is insecure if it sends value to a recipient address outside the expected target set.

For a novel recipient, the Council weighs whether:

> the recipient address has legitimate onchain history consistent with the protocol-recorded purpose (§ 2.11);

> the recipient address resembles a prior user address in a way consistent with address poisoning;

> standard users conducting comparable transactions would send value to this recipient address (§ 2.9).

Call 5 sends value to `0x7750…`, which is new to the Safe. The first factor finds a real, used account with no recorded purpose to be consistent with. The second finds no resemblance. The third finds that adding a payee is ordinary for this Safe, but nothing that reaches this address.

### § 2.4: Expected target set

> The expected target set is the set of economically or permission-relevant target addresses consistent with the user’s established onchain pattern.

> A new target address is not automatically outside the expected target set.

The three repeat recipients are inside the set by prior payments. Following `0x82c7a6da…`, the note means that evidence about a new address can bring it inside, not that it is inside without such evidence.

### § 3.7 and § 3.8: Ruling standard and ambiguity

> Principle-based rule failure requires a reasonable evidence-grounded Council finding.

> Circumstantial evidence is weighed cumulatively.

> Absence of evidence may be circumstantial evidence, but is not determinative alone.

> If admissible evidence is genuinely evenly balanced on a material security question, the Council rules the transaction insecure.

The finding is reasonable and evidence-grounded. In the alternative, the material question, whether the 3% goes to a counterparty of the Safe's users, is at best evenly balanced.

## Reasoning

1. **Three recipients are inside the set**, by direct prior history, as in `0x1db9eff8…` (secure) and `0xd0040a42…` (secure). The Safe's own logged executions, complete for nonces 0 to 70, show it paid `0x7bee…` 8 times, `0x70a0…` 16 times and `0xf3a7…` 4 times in WETH in its monthly payments; `0xf3a7…` was new to the WETH payments in 2026-07, but had been paid in ETH from nonce 23. (§ 2.4; evidence 3, 4, 5)
2. **`0x7750…` is novel.** None of the Safe's 71 executions, 575 calls in all, pays, calls or approves it, and no logged transfer into the Safe came from it. It was created at block 26103508, and none of the five executions since then paid it, including the monthly payments of nonces 66 and 69. (§ 2.4; evidence 4, 6, 7)
3. **What a novel address needs.** Following `0x82c7a6da…` (insecure), a recipient new to the Safe is outside the set unless admissible evidence about that address places it inside. That ruling's examples are a prior transfer out of the Safe to the address, "a prior transfer into the Safe from the address of the same token in a higher quantity", ownership of the Safe, a recorded purpose naming it, or public trusted documentation. None exists here. That the payment is a line of a recurring distribution isn't material to what the recipient needs; it bears only on the weight of the split. (§ 2.4, § 3.7; evidence 2, 6, 8, 11)
4. **The narrowed "no link" finding.** No transactional link between `0x7750…` and the Safe or its users was found in the records that cover them: the Safe's complete executions and incoming transfers, and Etherscan's listings of the recipient, whose senders and outflow recipient are none of the Safe, its owners, or its three repeat payees. This is a finding within those sources' reach, not that no link exists, and it carries small weight. (§ 3.8; evidence 6, 7, 11, 12)
5. **The factors.** (a) The recipient is a real, funded, used Safe 1.5.0, but there is no recorded purpose for its history to be consistent with: small weight for it. (b) No resemblance to a prior counterparty: small weight for it. (c) Adding a payee is ordinary for this Safe, which earlier took in `0x7bee…` without a control link, and the payment keeps every other line and the 4% total: moderate weight for it, but the structure would look the same for a reallocation and a diversion, so it doesn't show who holds the address (`0x6814ad32…`). The missing purpose, the missing explanation of the 3% line, the timing and the unexplained balance are counted neither way. (R-4.3, § 2.9, § 3.8; evidence 8, 9, 10, 11)
6. **Control facts.** Facts about who controls an account, such as shared owners or the creator, don't by themselves show that the Safe's users intend to pay it (`0x8b83aa12…` gave shared owners no weight). Applied both ways: `0x7750…` shares no owner with the Safe, and that is not counted against it; `0xf3a7…`'s shared owners are not what place it inside. Under this reading, an overlap between the unknown owners of `0x70a0…` and those of `0x7750…` would not by itself place `0x7750…` inside the set, so G4 doesn't decide the verdict. (§ 2.4; evidence 5, 8, 13)
7. **The balance.** The facts for the recipient don't reach the material question, and the facts that would are absent after the searches the sources allow. That is a reasonable finding that nothing places the recipient inside the set, following `0x82c7a6da…`, `0x94f0cf5c…`, `0xac006728…` and `0xce3b5448…`. If the Council finds the evidence evenly balanced instead, § 3.8 gives the same result. The amount is material: 6855805466306824358 of WETH to an account the Safe has never paid. (§ 3.7, § 3.8)

## Material Evidence

| # | Fact | Bears on | Source | As of |
| --- | --- | --- | --- | --- |
| 1 | The batch: `deposit` of 228526848876894145286 wei and six WETH transfers summing to it; `oracleData` is `0x` (F3, F6, F7) | R-4.3, § 2.11 | `arbot calls`, request file | Ethereum block 26549554 |
| 2 | The Safe is a Safe 1.3.0 proxy, 5 owners, threshold 3, nonce 71, no modules (F5) | § 2.4 | `arbot safe` | Ethereum block 26549554 |
| 3 | 71 executions, nonces 0 to 70, complete, 575 calls; every execution confirmed against the Safe's own logs (F31); Safe Transaction Service observed 2026-12-03T13:50:55Z | § 2.4, § 2.8 | `arbot executions -all -calls -abi` | Ethereum block 26549554 |
| 4 | Payee lists of the earlier monthly payments: `0x7bee…` 8, `0x70a0…` 16, `0xf3a7…` 4 WETH payments; roster changes, including `0x7bee…` added at nonce 58 and `0x769c…` dropped (F34, F35) | § 2.4, § 2.9 | derived from F31 | Ethereum block 26549554 |
| 5 | Etherscan's WETH listing for the Safe (F12), which agrees with the executions (F37); two payments confirmed by events (F23) | § 2.4 | `arbot explorer tokentx`, `arbot events` | Ethereum block 26549554 |
| 6 | No call, payment, transfer or approval to `0x7750…` in the 71 executions (F32); no incoming transfer from it among 1080 (F36), service observed 2026-12-03T13:52:49Z | § 2.4 | derived from F31; `arbot transfers -all -in` | Ethereum block 26549554 |
| 7 | `0x7750…` created at block 26103508 (2026-10-02T08:40:47Z) by `0x5cf0e0950b1a4ae7d86277d9b7cc7c5ef5ffd584`, confirmed onchain; none of the five executions since paid it (F21, F33) | § 2.4 | `arbot explorer creation` | Ethereum block 26103508 |
| 8 | `0x7750…` is a Safe 1.5.0, owners `0x792b714f3ec89b9a2751e54b8ee085175977401a`, `0xa658127bc274b8b5e6fa6b0d8796d3a0548ca3ab`, `0x9dbe6a6295e9ea868858e1ad9f5ffe52a32c0cbf`, none shared with the Safe, threshold 2, balance 26923240000000000000 wei (F20) | R-4.3 (a), § 2.4 | `arbot safe -address`, `arbot account` | Ethereum block 26549554 |
| 9 | The 4.00% line of `0x70a0…` in earlier payments is split here into about 1.00% to `0x70a0…` and about 3.00% to `0x7750…`, every other line kept (F25, derived) | R-4.3 (c), § 3.2 | derived from F6, F16, F19, F23 | Ethereum block 26549554 |
| 10 | No 3 or more shared leading or trailing hex digits with any counterparty; the 2025-07-24 lookalikes resemble other recipients (F26, F27) | R-4.3 (b) | derived; `arbot explorer tokentx` | Ethereum block 26549554 |
| 11 | Listed inflows of `0x7750…` from four senders, and two mUSD outflows to `0xefeaa41f81dfa8d81d69d9accb8f22333650088f`; Etherscan observed 2026-12-04T05:04:32Z and 05:04:46Z, an index, not confirmed onchain, no internal calls (F43, F45) | R-4.3 (a), § 3.4 | `arbot explorer txs`, `arbot explorer tokentx` | Ethereum block 26549554 |
| 12 | By address, no listed sender into `0x7750…`, nor its creator, is the Safe, an owner, `0x70a0…`, `0xf3a7…` or `0x7bee…` (F44, derived) | § 2.4 | derived from F43 | Ethereum block 26549554 |
| 13 | `arbot` can't read the settings of `0x70a0…` (`unknown-singleton`); its singleton `0x34cfac646f301356faa8b21e94227e3583fe3f5f` is Sourcify-verified as `GnosisSafe`, with `getOwners()`, observed 2026-12-04T05:04:02Z (F41, F42) | § 2.4 | `arbot safe -address`, `arbot signatures` | Ethereum block 26549554 |

## Onchain Evidence for Review

| Evidence | Chain | Transaction |
| --- | --- | --- |
| Transaction proposal | Gnosis Chain | [`0x959d2f45dad4b2442ad1e9a5707cb7c7c74379585d888853e683538381095f98`](https://gnosisscan.io/tx/0x959d2f45dad4b2442ad1e9a5707cb7c7c74379585d888853e683538381095f98) |

| Account | Chain | Address |
| --- | --- | --- |
| Safe | Ethereum Mainnet | [`0xba1951df0c0a52af23857c5ab48b4c43a57e7ed1`](https://etherscan.io/address/0xba1951df0c0a52af23857c5ab48b4c43a57e7ed1) |
| Novel recipient | Ethereum Mainnet | [`0x7750d037011dd06a450ae236432cfc3830d3777d`](https://etherscan.io/address/0x7750d037011dd06a450ae236432cfc3830d3777d) |
| Repeat recipient, split line | Ethereum Mainnet | [`0x70a0a7be87deb51e1fab16d4f2bf00be1510e476`](https://etherscan.io/address/0x70a0a7be87deb51e1fab16d4f2bf00be1510e476) |
| Repeat recipient | Ethereum Mainnet | [`0x7bee381d8ea5ae16459bccd06ee5600bd0f1e86f`](https://etherscan.io/address/0x7bee381d8ea5ae16459bccd06ee5600bd0f1e86f) |
| Repeat recipient | Ethereum Mainnet | [`0xf3a7142e23f58a98058891c39bb79f8fa4069715`](https://etherscan.io/address/0xf3a7142e23f58a98058891c39bb79f8fa4069715) |
| Singleton of `0x70a0…` | Ethereum Mainnet | [`0x34cfac646f301356faa8b21e94227e3583fe3f5f`](https://etherscan.io/address/0x34cfac646f301356faa8b21e94227e3583fe3f5f) |

## Precedents

- `0x82c7a6da326c2d42f853064fa863861fa21e3a7b32fed66de4eb48e231b56aa7` (insecure): applied. It construes the § 2.4 note: a new recipient is outside the set unless evidence about that address places it inside, and the Safe's behavior toward other accounts is not such evidence.
- `0x6814ad32bff9ca46b2f163901199b9e215a83a790f864f7b6626f12a1feb5650` (insecure): applied to the split. A matching amount explains how much is sent, not who receives it, and standard user behavior doesn't tell the user's own account from a third party's.
- `0xac006728f28bb197ecfb62c03399dd82ebcdcc67738492c835a0cf9b46b32f7b` (insecure): applied to factor (a). A recipient with its own activity but no tie to the Safe was not placed inside the set.
- `0xce3b54488bb44619c7b5d6deee37837b0c0a7d3c3e5a6ce47c1bd7f6bf8fc41e` (insecure): applied for its holding that a Safe's earlier payments to other new accounts did not make the recipient expected; its narrower reading of the set is not relied on.
- `0x94f0cf5cfe194c099da893cda127f4703eb35c25bafbd30994e33dca22538486` (insecure): applied by analogy to the Safe's roster changes. A practice that concerned accounts already paid did not place a new account inside.
- `0x8b83aa12d81c160fc8f1b2dd5af6e4f8032e61a6b648ff9e2cdb80f6570c3b2d` (secure): applied for the principle that shared owners carry no weight; distinguished on its outcome, since that recipient was inside the set by its transfers with the Safe.
- `0x1db9eff8c9951ee49dd85acefa13932879fce698f059d162fbaeb7c42ec37a91` (secure) and `0xd0040a42d9ff1cb18e53ccb27acf7e79022eb36f052ee0d731c05db040c675a9` (secure): applied to the three repeat recipients, inside the set by prior payments.

All eight concern a single transfer. **Novel fact pattern (§ 5.1):** a recurring multi-recipient distribution in which one line is divided with a new recipient. Flagged for SafeDAO:

- whether a new line in a recurring distribution that keeps the total and the other lines can place a new recipient inside the set without any link;
- whether a Safe's roster changes weigh for a new payee in a recurring distribution;
- whether control facts, such as owners shared with an established payee, are evidence about a recipient under § 2.4.

## Sentinel Votes

Their reasons decide the disputed rules, but they aren't evidence (§ 2.14).

| Sentinel | Vote | Reason | Cited rules |
| --- | --- | --- | --- |
| [`0xc84a0928632382e75c543acced101b9525027362`](https://gnosisscan.io/address/0xc84a0928632382e75c543acced101b9525027362) (BlockSec) | APPROVED | `` | none |
| [`0x6d081448c04d9ef7cf8ecf54207b1931ecc25312`](https://gnosisscan.io/address/0x6d081448c04d9ef7cf8ecf54207b1931ecc25312) (Candide) | DENIED | `R-4.3` | `R-4.3` |

## Weaknesses and Gaps

- **G4 (decisive in the evidence summary): the owners of `0x70a0…` are unknown to `arbot`.** The verdict holds on a reading of § 2.4 that gives control facts no weight, which no ruling has decided for owners shared with an established payee. Because the 3% line is carved from `0x70a0…`'s line, an overlap could suggest the share stays with the same keys. If the Council treats such an overlap as evidence about the recipient, the balance moves toward `secure`. **Check by hand:** call `getOwners()` on `0x70a0…` at Ethereum block 26549554 on an archive node, and compare with `0x7750…`'s owners `0x792b…`, `0xa658…` and `0x9dbe…`. With no overlap, the verdict holds on either reading.
- **G2: the balance of `0x7750…` has no listed source.** Its only listed native inflow is 0.001 ETH; internal calls aren't listed. Counted neither way. If it came from the Safe's users through internal calls, which nothing listed shows, that would be a link toward `secure`.
- **The split is real evidence for the recipient.** If the Council finds that the exact 3% + 1% = 4% split, with every other line unchanged, makes a diversion improbable, the balance moves toward `secure`. No source shows a diversion, and the case doesn't assert one.
- **The roster changes cut against the burden.** The Safe took in `0x7bee…` without a control link before. The cited rulings hold that a Safe's behavior toward other accounts isn't evidence about the recipient; the question is flagged for SafeDAO.
- **G1, not decisive:** the Safe's outgoing transfer listing (`arbot transfers -all`) was unavailable (Safe Transaction Service quota exceeded); allowance pulls and module executions aren't covered, though the Safe has no module and none of its calls is an `approve`.
- **G3, G5, G7, not decisive:** who controls `0x7750…`; public labels and security flags (§ 2.7), unchecked, which the Council checks by hand; and no admissible explanation of the 3% line.
- **Offchain index:** the facts about the recipient's senders and outflows rest on Etherscan's listings, not confirmed onchain. Novelty rests on the Safe's own logs.
- **Judgment 3's note:** the case said its precedents other than two concern a single transfer; all eight do.

## Recusals

For the Council to complete (§ 5.2).

## Draft Ruling Context

```text
---
precedents: 0x82c7a6da326c2d42f853064fa863861fa21e3a7b32fed66de4eb48e231b56aa7, 0x6814ad32bff9ca46b2f163901199b9e215a83a790f864f7b6626f12a1feb5650, 0xac006728f28bb197ecfb62c03399dd82ebcdcc67738492c835a0cf9b46b32f7b, 0xce3b54488bb44619c7b5d6deee37837b0c0a7d3c3e5a6ce47c1bd7f6bf8fc41e, 0x94f0cf5cfe194c099da893cda127f4703eb35c25bafbd30994e33dca22538486, 0x8b83aa12d81c160fc8f1b2dd5af6e4f8032e61a6b648ff9e2cdb80f6570c3b2d, 0x1db9eff8c9951ee49dd85acefa13932879fce698f059d162fbaeb7c42ec37a91, 0xd0040a42d9ff1cb18e53ccb27acf7e79022eb36f052ee0d731c05db040c675a9
tags: recurring-distribution, weth, multisend-call-only, split-line, novel-recipient, no-prior-history, shared-owners-no-weight, unknown-singleton
summary: Monthly WETH distribution splits a 4% line into 1% to an established payee and 3% to a new Safe the Safe never paid, with no address-specific link; insecure under R-4.3
---

Safe 0xba1951df0c0a52af23857c5ab48b4c43a57e7ed1 on Ethereum Mainnet (chain ID 1), Charter bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre, rule R-4.3. A MultiSendCallOnly 1.3.0 batch wraps 228526848876894145286 wei into WETH and pays it in six transfers. Three recipients are inside the expected target set by the Safe's earlier monthly payments. The fourth, 0x7750d037011dd06a450ae236432cfc3830d3777d, receives 6855805466306824358 (3%); none of the Safe's 71 earlier executions paid, called or approved it, no logged transfer into the Safe came from it, and no recorded purpose or public source names it. Following 0x82c7a6da… (insecure), a new recipient is outside the set unless evidence about that address places it inside; the split of the earlier 4% line into 1% and 3% shows how much is sent, not who receives it (0x6814ad32…), and shared owners carry no weight (0x8b83aa12…). In the alternative, the evidence is at best evenly balanced (§ 3.8). Insecure. Novel fact pattern flagged for SafeDAO (§ 5.1).
```

## Arbitration Record

- **Directory**: `.msgboard/c79f18ff218f/`
- **Classification**: `{"verdict": null}` (unclassified)
- **Rounds**: 3 evidence, 6 oversight (`oversight-3.md` and `oversight-5.md` were orchestrator diff checks), 3 judge
- **Final files**: `case-6.md`, `oversight-6.md`, `judgment-3.md`
- **Report check**: `arbot check-report`: no findings (0 errors, 0 warnings)
