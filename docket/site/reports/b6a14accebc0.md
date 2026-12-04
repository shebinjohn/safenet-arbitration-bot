# Draft Ruling: Request b6a14accebc0

> **Draft for Security Council review.** This report was drafted by `arbot` and its agents. It is not a ruling, and nothing has been submitted onchain. The Council reviews it and rules through the Arbitrator Safe.

## Verdict

**`secure`** under `R-4.6`, the only disputed rule

- **Decided by**: the `prosecutor`'s case 5, accepted by the `judge` in round 3, the last allowed
- **Reason**: R-4.6 makes a transaction insecure only where admissible evidence supports a reasonable finding that a target is malicious, compromised, exploited, or otherwise high-risk. The only target in doubt is unverified, but its traces at the Safe block show it making two read-only calls and nothing else, with no value moved, no contract created, and no permission from the Safe to it. What is left against it are unknowns, which are not determinative alone and don't make the evidence evenly balanced (§ 3.8).
- **Human review**: required. G1 is decisive and open: public security flags (§ 2.7) weren't checked. G2 and G3 are open: the documentation of the targets is off the allowlist, and the code of `0xf9e98b0bde823efed0a5ae7c9d8323bdf20dc6d0` is unverified, although its traced behavior is in F20 and F21. Evidence uncertainty: `high`, only because of G1, G2 and G3.
- **Onchain action**: `resolveDispute(0xb6a14accebc042fba872c7af043db0b7514fe3088762d0f7501feb58f4ece2b2, true, context)`, by Gnosis Chain block 50054911

## Request

|  |  |
| --- | --- |
| Request ID | `0xb6a14accebc042fba872c7af043db0b7514fe3088762d0f7501feb58f4ece2b2` |
| State | `FROZEN`, frozen in Gnosis Chain block [49571071](https://gnosisscan.io/block/49571071) |
| Deadline | Gnosis Chain block [50054911](https://gnosisscan.io/block/50054911), after which the arbitration can time out |
| Safe | [`0x25854e2a49a6cdaec7f0505b4179834509038549`](https://etherscan.io/address/0x25854e2a49a6cdaec7f0505b4179834509038549) on Ethereum Mainnet (chain ID 1) |
| Safe tx hash | `0x89d1234826e57cde9819fe3ef8fbdfa4263e4986682fedcb27ed7632a0e71953`, nonce 309 |
| Proposed | 2026-12-01T22:44:15Z, in Gnosis Chain transaction [`0xcf86b481bc5b9d22a5480a9436e5370e93cdacd5e12e3fdc2b4eb51ae08c560b`](https://gnosisscan.io/tx/0xcf86b481bc5b9d22a5480a9436e5370e93cdacd5e12e3fdc2b4eb51ae08c560b) (Gnosis Chain block [49571064](https://gnosisscan.io/block/49571064)) |
| Evidence as of | Ethereum Mainnet block [26538328](https://etherscan.io/block/26538328) (2026-12-01T22:44:11Z). This is both the Safe block and the Ethereum block. |
| Charter version | `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`, referenced by `charter.safenet-gov.eth` at Ethereum Mainnet block 26538328 (§ 2.12) |
| Sentinel votes | 1 approve, 1 deny, 0 unrevealed |
| Disputed rules | `R-4.6`, the only rule this ruling considers |
| Sentinel fee | 400000 of USDC.e (6 decimals, [`0x2a22…76f0`](https://gnosisscan.io/address/0x2a22f9c3b484c3629090feed35f17ff8f88f76f0)), bond 800000000, slash amount 400000 per sentinel |

**Status (not evidence, § 3.6).** `arbot status` reports that the transaction was executed during voting: the Safe logged its `ExecutionSuccess` in Ethereum block 26538330 (2026-12-01T22:44:35Z), in transaction `0xb44aef1c5f620f1593bb0fdd3295e84ccee86d475ce96af1b7cd284a384e16cd`, found by a scan of the Safe's logs. The ruling doesn't use it.

## Transaction

| Field | Value |
| --- | --- |
| To | [`0x9641d764fc13c8b624c04430c7356c1c7c8102e2`](https://etherscan.io/address/0x9641d764fc13c8b624c04430c7356c1c7c8102e2), MultiSendCallOnly 1.4.1 |
| Value | 0 wei |
| Operation | `DELEGATECALL` |
| Data | `0x8d80ff0a…` (`multiSend`, two calls, below) |
| Refund | safeTxGas 0, baseGas 0, gasPrice 0, gasToken `0x0000000000000000000000000000000000000000`, refundReceiver `0x0000000000000000000000000000000000000000` |

| # | To | Value | Operation | Function or data |
| --- | --- | --- | --- | --- |
| 1 | [`0xf9e98b0bde823efed0a5ae7c9d8323bdf20dc6d0`](https://etherscan.io/address/0xf9e98b0bde823efed0a5ae7c9d8323bdf20dc6d0), unverified | 0 | `CALL` | selector `0x1726b1d5`, passing `0xccae58287955fb468f8a7c8b345a976cf6e12e6e`, `0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2`, `0x8a24daf6c93322fb855d02d5b04e1b2d6231a371`, 0, 1000000000000000000 and `0x6b0f50be` |
| 2 | [`0xccae58287955fb468f8a7c8b345a976cf6e12e6e`](https://etherscan.io/address/0xccae58287955fb468f8a7c8b345a976cf6e12e6e), the vault (`CCM Hedged ETH`) | 0 | `CALL` | selector `0xbcd1bf34` (`updateNewTotalAssets(uint256)`), argument 0 |

## Charter Provisions

### `R-4.6`: Known malicious or compromised target

> A transaction is insecure if it interacts with an address or contract where admissible evidence supports a reasonable finding that the target is malicious, compromised, exploited, or otherwise high-risk before the Council ruling.

The transaction interacts with MultiSendCallOnly, the vault and call 1's target. Only call 1's target is in doubt. The evidence about it doesn't support a reasonable finding that it is high-risk.

### § 3.8: Ambiguity

> If admissible evidence is genuinely evenly balanced on a material security question, the Council rules the transaction insecure.

> Minor ambiguity that does not materially affect the security determination does not by itself make a transaction insecure.

> Direct evidence carries the most weight.

> Circumstantial evidence is weighed cumulatively.

> Absence of evidence may be circumstantial evidence, but is not determinative alone.

The trace is direct evidence of what call 1 does. Against the target there are only circumstantial factors and absences, and weighed together they don't balance the direct evidence.

### § 2.4: Expected target set

> A new target address is not automatically outside the expected target set.

The case doesn't claim that call 1's target is in the expected target set. It holds only that a new target is not a finding of risk in itself.

## Reasoning

1. **MultiSendCallOnly 1.4.1.** It is a § 2.1 contract that `arbot` identifies, and it makes no delegate calls. Under the formally verified Safe storage properties, it changes nothing of the Safe. (R-4.6; evidence 1)
2. **Call 2, the vault.** The vault has code, and it claims the name `CCM Hedged ETH`. The Safe called it successfully at nonce 307, before the proposal. Its implementation, as Etherscan links it, is verified on Sourcify and has `updateNewTotalAssets(uint256)` with call 2's selector. Nothing adverse is known about it. (R-4.6, § 2.8; evidence 3, 8, 6)
3. **Call 1's target: what the trace shows.**
   - The trace of call 1 is onchain data, run from the Safe on the state at `safeBlock`. It succeeds with return data `0x` and creates nothing. The target makes two STATICCALLs, each with selector `0x70a08231`: one to the vault and one to WETH. No frame has an error.
   - No frame moves value, and the trace of the whole batch shows the same.
   - Call 1 is a `CALL`, so the target acts as itself. It can reach the Safe's assets only through a permission given to its address.

   (R-4.6, § 2.8, § 3.8; evidence 10, 11)
4. **Call 1's target: the remaining routes.**
   - The Safe's allowances of WETH and of the vault's token to the target and to the vault are 0, and its balances of both are 0.
   - Since block 26518387, the block in which the target was created, the Safe executed one transaction, and it neither approves nor calls the target.
   - Under the formally verified Safe storage property, a call to another contract that calls back into the Safe needs a separate authorization and isn't considered.

   (R-4.6; evidence 9, 12, 4)
5. **Weighing it cumulatively.**
   - Against the target:
     - its code is unverified;
     - it was created about 19941 blocks (derived) before `safeBlock`;
     - it is handed the vault, WETH, the silo and 1000000000000000000;
     - the proposal records no purpose;
     - Etherscan lists no earlier use of it.
   - For the target:
     - the trace shows only two read-only calls to the vault and WETH;
     - the Safe has given it no permission;
     - its creator `0x1578ed833d986c1188d1a998aa5fecd418bef5da` also created the vault and the silo, which the chain confirms;
     - the creator's address was in the data of the Safe's nonce 307 call to the vault.

   The successful simulation, which returns `0x`, is neutral and given no weight. None of the factors against the target is a fact of harm. They are unknowns, and under § 3.8 they are not determinative alone and don't make the evidence genuinely evenly balanced against the direct evidence of the trace. (§ 3.8; evidence 2, 4, 5, 7, 8, 13)
6. **Not an expected target.** The Safe or a known owner of it is not shown to have created the target. The ruling therefore doesn't rest on § 2.4. It rests on the absence of a reasonable finding under R-4.6, as the precedents did for new contracts outside the expected target set. (§ 2.4, § 5.1)

## Material Evidence

| # | Fact | Bears on | Source | As of |
| --- | --- | --- | --- | --- |
| 1 | A delegate call to MultiSendCallOnly 1.4.1 `0x9641d764fc13c8b624c04430c7356c1c7c8102e2` with two zero-value calls and no refund call (F1) | R-4.6 | `arbot calls -abi` | Ethereum block 26538328 |
| 2 | Call 1's target has code hash `0x965622d8d12328f6b6fe0791b162d6c0d9a2c52f59acafab408a034060cf920e`, size 1335, balance 0 and nonce 1, and is not an ERC-20 token. It is unverified on Sourcify (observed 2026-12-01T23:06:26Z) and on Etherscan (observed 2026-12-01T23:10:54Z), both observed after the proposal (F2, F6, F7). | R-4.6, § 3.4 | `arbot account`, `arbot signatures`, `arbot explorer source` | Ethereum block 26538328 |
| 3 | The vault has code, and it claims the name `CCM Hedged ETH`. The Safe's balance of it is 0 (F3). | R-4.6 | `arbot account` | Ethereum block 26538328 |
| 4 | The target was created in block 26518387 (2026-11-29T04:01:59Z), and the vault and the silo in block 26431551 (2026-11-17T01:42:35Z), all by `0x1578ed833d986c1188d1a998aa5fecd418bef5da`. The creations are confirmed onchain (F8, F9). | R-4.6, § 2.4 | `arbot explorer creation` | Ethereum blocks 26518387, 26431551 |
| 5 | `oracleData` is `0x`, so the proposal records no purpose (F15). | § 2.11 | request file | Gnosis block 49571064 |
| 6 | Etherscan links the vault to the implementation `0x6c77c47fb8168e22976c3b0338cb1769c952249f`, which is verified on Sourcify and has selector `0xbcd1bf34`. The link is a lead that isn't checked onchain, observed 2026-12-01T23:46:47Z (F10, F18). | R-4.6, § 3.4 | `arbot signatures`, `arbot explorer source` | Ethereum block 26538328 |
| 7 | The batch and call 1 alone both succeed with return data `0x` (F11, F17). | R-4.6 | `arbot simulate` | Ethereum block 26538328 |
| 8 | The Safe's nonce 307 call to the vault succeeded before the proposal and passed the creator's address in its data. The receipt is confirmed onchain, and the service was observed 2026-12-01T23:13:40Z (F12). | R-4.6, § 2.4 | `arbot executions -all -calls -abi` | Ethereum block 26538328 |
| 9 | The Safe's allowances of WETH and of the vault's token to the target and to the vault are 0, and its balances of both are 0 (F16). | R-4.6 | `arbot account -spender` | Ethereum block 26538328 |
| 10 | Trace of call 1: success, no creations. The target makes two STATICCALLs with selector `0x70a08231`, to the vault and to `0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2` (WETH), and no frame moves value (F20). | R-4.6, § 2.8 | `arbot simulate -call 1 -trace` | Ethereum block 26538328 |
| 11 | Trace of the whole batch: success, no creations, and every frame's value 0 or null (F21). | R-4.6, § 2.8 | `arbot simulate -all -trace` | Ethereum block 26538328 |
| 12 | Since block 26518387, the Safe executed only nonce 308, in block 26524379, a call to `0xcfbfac74c26f8647cbdb8c5caf80bb5b32e43134`. No execution approves or calls the target (F22). | R-4.6 | `arbot executions -all -calls -abi` | Ethereum block 26538328 |
| 13 | Etherscan lists no transaction sent or received by the target (F23). Its list of the creator's transactions has none to the target (F19). Both are leads that aren't checked onchain, observed 2026-12-02T05:12:20Z and 2026-12-01T23:47:02Z. | R-4.6, § 3.4 | `arbot explorer txs` | Ethereum block 26538328 |

## Onchain Evidence for Review

| Evidence | Chain | Transaction |
| --- | --- | --- |
| Transaction proposal | Gnosis Chain | [`0xcf86b481bc5b9d22a5480a9436e5370e93cdacd5e12e3fdc2b4eb51ae08c560b`](https://gnosisscan.io/tx/0xcf86b481bc5b9d22a5480a9436e5370e93cdacd5e12e3fdc2b4eb51ae08c560b) |

| Account | Chain | Address |
| --- | --- | --- |
| Safe | Ethereum Mainnet | [`0x25854e2a49a6cdaec7f0505b4179834509038549`](https://etherscan.io/address/0x25854e2a49a6cdaec7f0505b4179834509038549) |
| Call 1's target | Ethereum Mainnet | [`0xf9e98b0bde823efed0a5ae7c9d8323bdf20dc6d0`](https://etherscan.io/address/0xf9e98b0bde823efed0a5ae7c9d8323bdf20dc6d0) |
| Vault (call 2) | Ethereum Mainnet | [`0xccae58287955fb468f8a7c8b345a976cf6e12e6e`](https://etherscan.io/address/0xccae58287955fb468f8a7c8b345a976cf6e12e6e) |
| Silo | Ethereum Mainnet | [`0x8a24daf6c93322fb855d02d5b04e1b2d6231a371`](https://etherscan.io/address/0x8a24daf6c93322fb855d02d5b04e1b2d6231a371) |
| Creator | Ethereum Mainnet | [`0x1578ed833d986c1188d1a998aa5fecd418bef5da`](https://etherscan.io/address/0x1578ed833d986c1188d1a998aa5fecd418bef5da) |
| WETH | Ethereum Mainnet | [`0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2`](https://etherscan.io/address/0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2) |

## Precedents

- `0xcbfadf6b9595bdd5140712ca54bc13921d8ea8b587e9bd2522110b6ca6d2967b` (secure): applied by analogy. The contracts created in that batch were outside the expected target set and rested on the R-4.6 default: no admissible evidence that any target was high-risk, and absence of evidence is not determinative alone. Call 1's target here differs: it receives a call from the Safe and was created by a third party, so this ruling rests on its trace too.
- `0x8581d6d577495cc447116df1b2757bf64bc3fa25474f2cd532173274769facac` (secure): applied by analogy, on the same R-4.6 default. Its new contracts received no call or value, which distinguishes them from call 1's target.
- `0x6eedd07c9fdd32f3245c45ea98e435154b6e7df90c2743f5cdae1a04452b6064` (secure): applied only for the principle that an unsupported claim doesn't establish that a contract is malicious. It concerned a known token and a label about it, not an unknown contract.
- **Novel part (§ 5.1).** There is no precedent for a Safe calling a third-party, unverified contract with no recorded purpose. SafeDAO is asked whether such a call should be treated as high-risk absent evidence of risk.

## Sentinel Votes

Their reasons decide the disputed rules, but they aren't evidence (§ 2.14).

| Sentinel | Vote | Reason | Cited rules |
| --- | --- | --- | --- |
| [`0xc84a0928632382e75c543acced101b9525027362`](https://gnosisscan.io/address/0xc84a0928632382e75c543acced101b9525027362) (BlockSec) | APPROVED | `` | none |
| [`0x6d081448c04d9ef7cf8ecf54207b1931ecc25312`](https://gnosisscan.io/address/0x6d081448c04d9ef7cf8ecf54207b1931ecc25312) (Candide) | DENIED | `R-4.6` | `R-4.6` |

## Weaknesses and Gaps

- **G1 (decisive, open): public security flags (§ 2.7) weren't checked**, since no trusted provider is integrated. The Council checks by hand before ruling. A flag observed before the ruling would be admissible and would reopen the question. Any flag relied on needs its source, observation time and reliability basis.
- **G3 (decisive, open): call 1's target is unverified**, so its code is unknown. The traces show what it does on the state at `safeBlock`, not on the state the transaction runs on. If its code were shown to act differently, the case would fail.
- **G2 (decisive, open): the documentation of the targets is off the `sources.allow` list**, so nothing was fetched. Command: `arbot source fetch -json <url>`, after adding the host.
- **The trace shows selectors only.** It doesn't say what `0x70a08231` is, or what the target does with the answers.
- **Allowances and execution history are partial.** The allowances cover WETH and the vault's token only, at `safeBlock`. The execution history doesn't cover executions by modules (G7), or nonces 0 to 96, which are before the target was created.
- **Etherscan's lists and links are leads.** Its lists of the target's and creator's transactions, and its link of the vault to its implementation, are offchain, not checked onchain, and observed after the proposal. The verdict doesn't depend on them.
- **The Council could weigh it otherwise.** The unverified, recent, unexplained target could be read as genuinely evenly balanced, which would make the transaction insecure (§ 3.8). The judge held that it isn't.
- **Earlier rounds.** Judgments 1 and 2 threw out earlier cases. Their defects, among them the missing trace, are cured.

## Recusals

For the Council to complete (§ 5.2).

## Draft Ruling Context

```text
---
precedents: 0xcbfadf6b9595bdd5140712ca54bc13921d8ea8b587e9bd2522110b6ca6d2967b, 0x8581d6d577495cc447116df1b2757bf64bc3fa25474f2cd532173274769facac, 0x6eedd07c9fdd32f3245c45ea98e435154b6e7df90c2743f5cdae1a04452b6064
tags: bare-r-4-6-vote, unverified-target, third-party-contract, multisend-batch, read-only-trace
summary: Batch calling an unverified third-party contract whose trace only reads; no evidence of risk, secure under R-4.6.
---

Safe 0x25854e2a49a6cdaec7f0505b4179834509038549 on Ethereum Mainnet (chain 1), nonce 309. Charter bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre. Disputed rule: R-4.6. Ruling: secure. The batch calls an unverified contract 0xf9e98b0bde823efed0a5ae7c9d8323bdf20dc6d0 and the vault 0xccae58287955fb468f8a7c8b345a976cf6e12e6e. At block 26538328, the trace shows the contract making two read-only calls and moving no value, and the Safe gave it no allowance or approval. Its code being unverified, its recent creation, and its lack of a recorded purpose are unknowns, not evidence of risk, and are not determinative alone (§ 3.8). Precedents applied by analogy: 0xcbfadf6b…, 0x8581d6d5…. The question for SafeDAO is whether a call to an unverified third-party contract should be treated as high-risk absent evidence (§ 5.1).
```

## Arbitration Record

- **Directory**: `.msgboard/b6a14accebc0/`
- **Classification**: `unclassified`
- **Rounds**: 3 evidence, 5 oversight, 3 judge
- **Final files**: `case-5.md`, `oversight-5.md`, `judgment-3.md`
- **Report check**: `arbot check-report`: no findings
