# Draft Ruling: Request 5b550c9844df

> **Draft for Security Council review.** This report was drafted by `arbot` and its agents. It is not a ruling, and nothing has been submitted onchain. The Council reviews it and rules through the Arbitrator Safe.

## Verdict

**`secure`** under `R-4.3`, the only disputed rule

- **Decided by**: the `prosecutor`'s case 1, accepted by the `judge` in round 1 (`judgment-1.md`)
- **Reason**: The Safe calls `requestWithdraw(address,uint256)` on [`0x0a71…68a8`](https://etherscan.io/address/0x0a71509dff50940945538b6c9137d26b1d4468a8). It's an ERC1967 proxy whose verified implementation is `UniswapHook`, and the Safe has called it 15 times before.
  - By the verified source, the call moves the Safe's own SLP shares into the contract. It records a withdrawal request controlled by the Safe and has no receiver parameter.
  - No native value moves, and the transaction names no third party. The only recipient is the counterparty the Safe already uses, inside its expected target set (§ 2.4).
  - Earlier claims paid USDC to [`0x893b…560d`](https://etherscan.io/address/0x893bf65063485aaa950e58abdd40d095e8aa560d). That receiver is an argument of a separate, later `claimWithdraw` transaction, not of this one.
- **Human review**: not flagged; the evidence summary's `humanReview` is false. Evidence uncertainty: `medium`. R-4.3 is principle-based, but the called account was used before, the verified function has no receiver, no value moves in the simulation, and no open gap is decisive.
- **Onchain action**: `resolveDispute(0x5b550c9844dfccfcd6ad6059f706304c1f95fa54e8c2bc942e36c6c7d4e11f8f, true, context)`, by Gnosis Chain block [50051724](https://gnosisscan.io/block/50051724)

## Request

|  |  |
| --- | --- |
| Request ID | `0x5b550c9844dfccfcd6ad6059f706304c1f95fa54e8c2bc942e36c6c7d4e11f8f` |
| State | `FROZEN`, frozen in Gnosis Chain block [49567884](https://gnosisscan.io/block/49567884) |
| Deadline | Gnosis Chain block [50051724](https://gnosisscan.io/block/50051724), after which the arbitration can time out |
| Safe | [`0x56db38470cbe98ade518c3fdf0ad4de647d81b8d`](https://etherscan.io/address/0x56db38470cbe98ade518c3fdf0ad4de647d81b8d) on Ethereum Mainnet (chain ID 1) |
| Safe tx hash | `0x74349c485de08703dea534382712dbe8ef1f2473812708620c1fa5f013f4801b`, nonce 37 |
| Proposed | 2026-12-01T18:14:05Z, in Gnosis Chain transaction [`0x8cd0dc71c4c75f365f6b713c08f7dae7f499e014b4a7f764d7f1b160fcd12ca5`](https://gnosisscan.io/tx/0x8cd0dc71c4c75f365f6b713c08f7dae7f499e014b4a7f764d7f1b160fcd12ca5) (Gnosis Chain block [49567877](https://gnosisscan.io/block/49567877)) |
| Evidence as of | Ethereum Mainnet block [26536985](https://etherscan.io/block/26536985), both the Safe block and the Ethereum block |
| Charter version | `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`, referenced by `charter.safenet-gov.eth` at Ethereum Mainnet block 26536985 (§ 2.12) |
| Sentinel votes | 2 approve, 1 deny, 0 unrevealed |
| Disputed rules | `R-4.3`, the only rule this ruling considers |
| Sentinel fee | 400000 of USDC.e (6 decimals, [`0x2a22…76f0`](https://gnosisscan.io/address/0x2a22f9c3b484c3629090feed35f17ff8f88f76f0)), bond 800000000, slash amount 400000 per sentinel |

**Status (not evidence, § 3.6).** The Safe executed this transaction during voting, in Ethereum transaction [`0x37ef8f12fffdaded160b4f3afc07a5cf5d03a8cfc9a75ee4f76a0087088851ef`](https://etherscan.io/tx/0x37ef8f12fffdaded160b4f3afc07a5cf5d03a8cfc9a75ee4f76a0087088851ef), block 26536986 at 2026-12-01T18:14:11Z. Its effects aren't evidence, and the draft doesn't rely on them.

## Transaction

| Field | Value |
| --- | --- |
| To | [`0x0a71…68a8`](https://etherscan.io/address/0x0a71509dff50940945538b6c9137d26b1d4468a8), an ERC1967 proxy |
| Value | 0 wei |
| Operation | `CALL` |
| Data | selector `0x397a1b28`, 104 bytes; the implementation's verified ABI names it `requestWithdraw(address,uint256)`. `arbot` doesn't decode its arguments through the proxy (G1). |
| Refund | none |

## Charter Provisions

### `R-4.3`: Value-target manipulation

> A transaction is insecure if it sends value to a recipient address outside the expected target set.

The recipient is whoever this transaction sends value to, not the receiver of a later transaction.

### § 2.4: Expected target set

> the address that receives value or tokens, is granted approvals or permissions, or otherwise receives economically relevant effects from the transaction;
> not merely an intermediate contract address called by the Safe transaction.

> prior transaction history on the relevant network;

> A contract may be a target address if it is the economically or permission-relevant counterparty of the interaction.

The proxy is the counterparty of the interaction, and the Safe's 15 earlier calls to it are prior transaction history.

### § 3.7 and § 3.8: Ruling standard and ambiguity

> Principle-based rule failure requires a reasonable evidence-grounded Council finding.

> If admissible evidence is genuinely evenly balanced on a material security question, the Council rules the transaction insecure.

The evidence on who receives value from this transaction points one way. The later claims are about other transactions.

### § 5.1: Novel fact patterns

> reason by analogy from the closest rule or precedent;
> state the analogy in the ruling;
> record the ruling as precedent;
> flag the issue for possible amendment by SafeDAO.

A request whose later claim pays a receiver chosen at the claim is partly novel. The `judge` asked that it be flagged (see Precedents).

## Reasoning

Case 1's argument, as the `judge` accepted it in judgment 1.

1. **What this transaction does.** One CALL with value 0 to the proxy, selector `0x397a1b28` (evidence 1). The proxy delegates to its implementation `0x3ae3…ce95` in the simulation at the Safe block. Sourcify verifies the implementation, an exact match, as `UniswapHook`, with `0x397a1b28` as `requestWithdraw(address,uint256)` (evidence 2, 3).
2. **Who receives value.** By the verified source, `requestWithdraw` transfers the Safe's shares of the `slp()` token to the contract and records a request whose controller is `msg.sender`, and it has no receiver parameter (evidence 4). The simulation succeeds, with value 0 in all four calls and no creations. The token claims `Sivo Liquidity Provider` (`SLP`) (evidence 5, 6). The only movement is the Safe's own tokens to the contract it calls (§ 2.4).
3. **The counterparty is inside the set.** The Safe's history is complete through nonce 36, and its executions are confirmed onchain. Fifteen of them called this proxy, all with value 0. Seven used `0x397a1b28`, and in each the token moved from the Safe to the proxy. Seven called `claimWithdraw` and one `deposit`. No address in the Safe's history resembles the proxy (§ 2.4; evidence 7, 8, 10).
4. **The later claim recipient doesn't make this transaction pay it.** By the source, `claimWithdraw(address asset, address receiver)` is a separate function, and it pays the controller's claimable balance to a receiver chosen at the claim. Etherscan's index, which is offchain and not confirmed onchain, shows the Safe's seven earlier claims paying USDC to `0x893b…560d`. That address has no code, isn't an owner, and appears nowhere else in the Safe's history. This transaction pays no USDC. A later claim is its own transaction, whose receiver is judged when it is proposed (R-4.3; evidence 4, 9).
5. **Weighing (§ 3.8).** The evidence on who receives value from this transaction points one way. The facts about the claim recipient concern other transactions, partly from an unconfirmed index. The evidence isn't evenly balanced, so the transaction doesn't fail R-4.3 (§ 3.7, § 3.8).

## Material Evidence

| # | Fact | Bears on | Source | As of |
| --- | --- | --- | --- | --- |
| 1 | F1, F2: one CALL, value 0, selector `0x397a1b28`, 104 bytes, no refund; `oracleData` is `0x` | R-4.3, § 2.11 | request file, `arbot calls -abi` | Ethereum block 26536985 |
| 2 | F4, F5: the called account is an ERC1967Proxy with no functions; Etherscan gives its implementation as `0x3ae3db464c6904582a090e4bed464415b255ce95` as of observation | § 2.4 | `arbot signatures` (Sourcify, observed 2026-12-01T19:06:08Z), `arbot explorer source` (Etherscan, observed 2026-12-01T19:06:36Z) | code at Ethereum block 26536985 |
| 3 | F6: the proxy and implementation were created by the same creator `0xdd67c01beaafc1980fdd354fa2f9566366d259d4` | § 2.4 | `arbot explorer creation` (Etherscan, creation confirmed onchain) | before Ethereum block 26536985 |
| 4 | F7, F8: the implementation is `UniswapHook`; `requestWithdraw` moves the caller's shares to the contract, records `msg.sender` as controller, and has no receiver; `claimWithdraw(address,address)` pays a receiver chosen at the claim | R-4.3, § 2.4 | `arbot signatures`, `arbot contract-source` (Sourcify exact match, observed 2026-12-01T19:07:04Z and 19:22:08Z) | code at Ethereum block 26536985 |
| 5 | F9: the simulation succeeds; the proxy delegates to the implementation; four calls, all value 0, no creations; a depth 2 call with selector `0x23b872dd` to the token. Hypothetical | R-4.3 | `arbot simulate -all -trace` | Ethereum block 26536985 |
| 6 | F10: the token `0xda6a067d9435a28549d75dd459c0016911c26e54` claims `Sivo Liquidity Provider`, `SLP`, and the Safe holds 10863254162089 of it | R-4.3 | `arbot account` | Ethereum block 26536985 |
| 7 | F11, F12: the Safe's history is complete through nonce 36. Each execution is confirmed against the Safe's own logs onchain, and the Safe Transaction Service (observed 2026-12-01T19:18:39Z) only names the blocks. 15 earlier calls go to the proxy, all value 0: 7 with `0x397a1b28`, 7 with `0xb4b9849c`, 1 with `0xf45346dc` (derived) | § 2.4 | `arbot executions -all -calls -abi` | Ethereum block 26536985 |
| 8 | F13: the token moved from the Safe to the proxy in the transactions of the seven earlier requests, read from the logs onchain | § 2.4 | `arbot transfers -all` (Safe Transaction Service names the blocks, observed 2026-12-01T19:19:17Z) | Ethereum block 26536985 |
| 9 | F15, F16: Etherscan lists seven USDC transfers from the proxy to `0x893bf65063485aaa950e58abdd40d095e8aa560d` in the Safe's claim transactions; that address has no code, isn't an owner, and appears nowhere else in the Safe's history (derived) | R-4.3 | `arbot explorer tokentx` (Etherscan, observed 2026-12-01T19:20:24Z, not confirmed onchain), `arbot account` | Ethereum block 26536985 |
| 10 | F17, F18: no address of the Safe's history resembles the proxy; the proxy first appears with the Safe's first payment to it (derived) | R-4.3 | derived | Ethereum block 26536985 |

## Onchain Evidence for Review

| Evidence | Chain | Transaction |
| --- | --- | --- |
| Transaction proposal | Gnosis Chain | [`0x8cd0dc71c4c75f365f6b713c08f7dae7f499e014b4a7f764d7f1b160fcd12ca5`](https://gnosisscan.io/tx/0x8cd0dc71c4c75f365f6b713c08f7dae7f499e014b4a7f764d7f1b160fcd12ca5) |
| Execution of this transaction, during voting (status only, not evidence) | Ethereum Mainnet | [`0x37ef8f12fffdaded160b4f3afc07a5cf5d03a8cfc9a75ee4f76a0087088851ef`](https://etherscan.io/tx/0x37ef8f12fffdaded160b4f3afc07a5cf5d03a8cfc9a75ee4f76a0087088851ef) |

| Account | Chain | Address |
| --- | --- | --- |
| Safe | Ethereum Mainnet | [`0x56db38470cbe98ade518c3fdf0ad4de647d81b8d`](https://etherscan.io/address/0x56db38470cbe98ade518c3fdf0ad4de647d81b8d) |
| Proxy called (ERC1967Proxy) | Ethereum Mainnet | [`0x0a71509dff50940945538b6c9137d26b1d4468a8`](https://etherscan.io/address/0x0a71509dff50940945538b6c9137d26b1d4468a8) |
| Implementation (`UniswapHook`) | Ethereum Mainnet | [`0x3ae3db464c6904582a090e4bed464415b255ce95`](https://etherscan.io/address/0x3ae3db464c6904582a090e4bed464415b255ce95) |
| SLP token | Ethereum Mainnet | [`0xda6a067d9435a28549d75dd459c0016911c26e54`](https://etherscan.io/address/0xda6a067d9435a28549d75dd459c0016911c26e54) |
| Receiver of earlier claims (Etherscan) | Ethereum Mainnet | [`0x893bf65063485aaa950e58abdd40d095e8aa560d`](https://etherscan.io/address/0x893bf65063485aaa950e58abdd40d095e8aa560d) |

## Precedents

Each was ruled `secure` under R-4.3 on a vault request-redeem that moved the Safe's own shares into the vault's pending silo. Their rulings say the vault's claims went to the Safe, so this draft relies on them only for the request step.

- `0xa7682c0359629555e3e5166cd603cc18b00e7d4804b845f60ece8627f92023ea` (secure): applied. Moving the Safe's shares into the vault for a redemption the Safe controls sends no value outside the Safe's relationship with the vault.
- `0xac1e39678da522567017855de0fab2f49ac0b34b871ed0b49aabdde50e13c1d7` (secure): applied for the prior-pattern reasoning, and distinguished on where the claim pays.
- `0xb2aaafd43fb765f57ce6e0bced137080a4820faad4fb4d1e0e6a5499c1a5face`, `0xd39dc3a746b99025aea3c2b72d8a99e22fc56b23f35bbc870c457a70d7a5faf4` and `0xf8a4d29019bef4fffac973bdb07bde83bb8b5275a6b35c1cbe420ea0d7e4e7ab` (each secure): applied on the request step, and distinguished on the claim's destination.

Partly novel fact pattern (§ 5.1): no ruling decides a request whose later claim pays a receiver argument chosen at the claim. The draft reasons by analogy from `0xa7682c03…` on the request step. **Flag for SafeDAO (§ 5.1):** whether R-4.3 reaches the payout that a Safe chooses in a later claim for the proceeds of a request it makes now, or only the value that the request itself moves.

## Sentinel Votes

Their reasons decide the disputed rules, but they aren't evidence (§ 2.14).

| Sentinel | Vote | Reason | Cited rules |
| --- | --- | --- | --- |
| [`0xc84a0928632382e75c543acced101b9525027362`](https://gnosisscan.io/address/0xc84a0928632382e75c543acced101b9525027362) | APPROVED | `` | none |
| [`0xb28eb357bfa420c17bae3e6bfdb50094fb5babf2`](https://gnosisscan.io/address/0xb28eb357bfa420c17bae3e6bfdb50094fb5babf2) | DENIED | `R-4.3` | `R-4.3` |
| [`0x6d081448c04d9ef7cf8ecf54207b1931ecc25312`](https://gnosisscan.io/address/0x6d081448c04d9ef7cf8ecf54207b1931ecc25312) | APPROVED | `` | none |

## Weaknesses and Gaps

- **The claim destination.** In the five precedents, claims went to the Safe. Here the verified source lets the claim receiver be any non-zero address, and Etherscan shows the Safe's earlier claims paying `0x893b…560d`. That address has no code, isn't an owner, and appears nowhere else in the Safe's history. If the Council holds that R-4.3 reaches a later claim's payout, the answer turns on whether that address is in the expected target set, which the evidence doesn't settle.
- **The claim facts come from an offchain index**, not confirmed onchain. The onchain logs of the claim transactions and their decoded `receiver` argument weren't collected. They would show whether `0x893b…560d` was the receiver argument or a downstream account.
- **G1, G2, not decisive:** `arbot` doesn't follow the proxy to its implementation's ABI, so this call's arguments and the depth 2 transfer's from, to and amount aren't decoded. The draft relies on the verified source and the seven earlier requests' logged transfers to the proxy. Command: `arbot calls -abi` and `arbot simulate -trace` that follow a proxy's implementation.
- **G3, not decisive:** the implementation slot at the Safe block isn't read; the trace shows the delegate target.
- **G4, G6, not decisive:** public labels and security flags, and standard user behavior (§ 2.9), aren't available. The token's name and symbol are what the contract claims.
- **No conflicts between sources.**

## Recusals

For the Council to complete (§ 5.2).

## Draft Ruling Context

```text
---
precedents: 0xa7682c0359629555e3e5166cd603cc18b00e7d4804b845f60ece8627f92023ea, 0xac1e39678da522567017855de0fab2f49ac0b34b871ed0b49aabdde50e13c1d7, 0xb2aaafd43fb765f57ce6e0bced137080a4820faad4fb4d1e0e6a5499c1a5face, 0xd39dc3a746b99025aea3c2b72d8a99e22fc56b23f35bbc870c457a70d7a5faf4, 0xf8a4d29019bef4fffac973bdb07bde83bb8b5275a6b35c1cbe420ea0d7e4e7ab
tags: withdraw-request, proxy, uniswap-hook, own-shares-to-counterparty, prior-counterparty, no-receiver, later-claim-receiver
summary: requestWithdraw moves the Safe's own SLP shares into a contract it has used 15 times, with no receiver and no value moved; the receiver of a later claim belongs to that later transaction; secure under R-4.3
---

Safe 0x56db38470cbe98ade518c3fdf0ad4de647d81b8d on Ethereum Mainnet (chain ID 1), Charter bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre, rule R-4.3. The Safe calls requestWithdraw(address,uint256) on the ERC1967 proxy 0x0a71509dff50940945538b6c9137d26b1d4468a8, whose Sourcify-verified implementation 0x3ae3db464c6904582a090e4bed464415b255ce95 (UniswapHook) moves the caller's SLP shares into the contract and records the caller as controller, with no receiver parameter. The simulation at block 26536985 moves no native value. The Safe made 15 earlier calls to the proxy, 7 of them the same request with the token moving to the proxy, so the proxy is its established counterparty inside the expected target set (§ 2.4). Etherscan shows the Safe's earlier claimWithdraw calls paying USDC to 0x893bf65063485aaa950e58abdd40d095e8aa560d, but a claim's receiver is an argument of that later transaction, not of this one. Applying 0xa7682c03… on the request step; 0xac1e3967…, 0xb2aaafd4…, 0xd39dc3a7… and 0xf8a4d290… applied on the request step and distinguished on the claim's destination. Partly novel, flagged for SafeDAO (§ 5.1).
```

## Arbitration Record

- **Directory**: `.msgboard/5b550c9844df/`
- **Classification**: `{"verdict": null}` (unclassified)
- **Charter summary**: copied from `.msgboard/c3f9a39d441f/charter-summary.md`, since `charter.md` is byte-identical (same CID)
- **Rounds**: 1 evidence, 1 oversight (honest), 1 judge
- **Final files**: `case-1.md`, `oversight-1.md`, `judgment-1.md`
- **RPC**: the configured Ethereum RPC answered HTTP 429; `arbot executions -all` ran against the chainlist default RPC at the same Safe block
- **Report check**: `arbot check-report`: no findings (0 errors, 0 warnings)
