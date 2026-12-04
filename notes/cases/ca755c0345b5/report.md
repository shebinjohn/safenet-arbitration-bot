# Draft Ruling: Request ca755c0345b5

> **Not accepted.** The `judge` accepted no case in 2 judgments. This report gives the last case and the reasons that it was thrown out, for the Council to rule on without a draft. The second judgment held that no argument can settle the verdict while the receiver fields in the transaction's own calldata stay unread. Both cases so far drew their verdicts, `insecure` and then `secure`, from those fields being unread. So the arbitration stopped there instead of using a third judgment.

## Verdict

**No accepted case** under `R-4.3`, the only disputed rule

- **Decided by**: no accepted case. The judged cases were:
  - case 3 argued `insecure` under § 3.8, thrown out in judgment 1: it rested on the receiver being undecoded, not on evidence that it is a wrong one. It didn't argue which address is the § 2.4 target of a bridge deposit, and it misapplied its precedents;
  - case 5 argued `secure`, conditionally, thrown out in judgment 2:
    - the verdict depended on a hand check of the same unread field;
    - the fee recipients and `bridgeData.receiver` weren't shown inside the expected target set;
    - `0x6b655b88…` (secure) was applied beyond its premise of an identified recipient.
- **Reason**: The Safe approves 1000000000 of USDT to the LI.FI diamond [`0x1231…4eae`](https://etherscan.io/address/0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae) and calls its LayerSwapFacet's `swapAndStartBridgeTokensViaLayerSwap`, in one MultiSendCallOnly batch.
  - By the facet's verified source, the tokens go to a `depositoryReceiver`, fee recipients and a destination-chain `bridgeData.receiver`, all call arguments. No `arbot` command decodes them.
  - In the Safe's four earlier LayerSwap executions, the logged transfers all ended at [`0x2fc6…befe`](https://etherscan.io/address/0x2fc617e933a52713247ce25730f6695920b3befe).
  - Whether this proposal's recipients are inside the expected target set turns on the unread fields.
- **Human review**: required. The evidence summary's `humanReviewReasons`:
  - "G1 is decisive and open: the receiver fields in the call data are not decoded by arbot, and no arbot command looks up words of the data or compares two calls' data."
  - "G2 is decisive and open: the simulation shows no recipients of the transferFrom frames."
  - "The value of LAYERSWAP_DEPOSITORY() and the depository's whitelist are not read (G3, G9); public security flags, the protocols' documentation text and `0x2fc617e933a52713247ce25730f6695920b3befe`'s recent activity were not checked (G4, G5)."

  Evidence uncertainty: `high`. The `detective` first suggested `secure` on the Safe's pattern, then withdrew the suggestion, since the receivers are per-call arguments.
- **Onchain action**: for the Council to decide, by Gnosis Chain block [50027743](https://gnosisscan.io/block/50027743)

## Request

|  |  |
| --- | --- |
| Request ID | `0xca755c0345b5141657774799a27e03030689f9e2783c34e11a064bc9f88d8ac2` |
| State | `FROZEN`, frozen in Gnosis Chain block [49543903](https://gnosisscan.io/block/49543903) |
| Deadline | Gnosis Chain block [50027743](https://gnosisscan.io/block/50027743), after which the arbitration can time out |
| Safe | [`0x2b33c1ab1fcd2b5f29bb7306ca5f1919ae06fa39`](https://etherscan.io/address/0x2b33c1ab1fcd2b5f29bb7306ca5f1919ae06fa39) on Ethereum Mainnet (chain ID 1), a Safe 1.3.0 proxy with singleton `0x3e5c63644e683549055b9be8653de26e0b4cd36e` (1.3.0+L2), 5 owners, threshold 2 |
| Safe tx hash | `0xb01cc3fe0d37caf0741db60cc41208729b6fea2a4fd2282cdcc952483551f5f4`, nonce 53 |
| Proposed | 2026-11-30T08:23:00Z, in Gnosis Chain transaction [`0x4e50829a5e32bd5e20a8732081d7d47311011667ecba821d917e9bed50ee01b0`](https://gnosisscan.io/tx/0x4e50829a5e32bd5e20a8732081d7d47311011667ecba821d917e9bed50ee01b0) (Gnosis Chain block [49543895](https://gnosisscan.io/block/49543895)) |
| Evidence as of | Ethereum Mainnet block [26526868](https://etherscan.io/block/26526868) (2026-11-30T08:22:59Z), both the Safe block and the Ethereum block |
| Charter version | `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`, referenced by `charter.safenet-gov.eth` at Ethereum Mainnet block 26526868 (§ 2.12) |
| Sentinel votes | 1 approve, 1 deny, 0 unrevealed |
| Disputed rules | `R-4.3`, the only rule this ruling considers |
| Sentinel fee | 400000 of USDC.e (6 decimals, [`0x2a22f9c3b484c3629090feed35f17ff8f88f76f0`](https://gnosisscan.io/address/0x2a22f9c3b484c3629090feed35f17ff8f88f76f0)), bond 800000000, slash amount 400000 per sentinel |

**Status (not evidence, § 3.6).** As of Ethereum block 26527058:
- `arbot status` reports the transaction `not-executed`. The Safe's nonce is still 53, the transaction's nonce, which isn't stale.
- No other proposal for the Safe is queued.

## Transaction

| Field | Value |
| --- | --- |
| To | [`0x40a2…130d`](https://etherscan.io/address/0x40a2accbd92bca938b02010e17a5b8929b49130d) (MultiSendCallOnly 1.3.0) |
| Value | 0 wei |
| Operation | `DELEGATECALL` |
| Data | a `multiSend` batch, as `arbot calls` decodes it below |
| Refund | safeTxGas 0, baseGas 0, gasPrice 0, gasToken `0x0000000000000000000000000000000000000000`, refundReceiver `0x0000000000000000000000000000000000000000` |

The batch makes two calls, with no refund call:

| # | To | Value | Operation | Function or data |
| --- | --- | --- | --- | --- |
| 1 | [`0xdac17f958d2ee523a2206206994597c13d831ec7`](https://etherscan.io/address/0xdac17f958d2ee523a2206206994597c13d831ec7), a token that claims `Tether USD` (`USDT`), 6 decimals | 0 | `CALL` | `approve(0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae, 1000000000)` |
| 2 | [`0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae`](https://etherscan.io/address/0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae), Sourcify-verified `LiFiDiamond` | 0 | `CALL` | selector `0x4c279d6b`, 1444 bytes, undecoded by `arbot` (G1); the facet's verified ABI names it `swapAndStartBridgeTokensViaLayerSwap` |

## Charter Provisions

### `R-4.3`: Value-target manipulation

> A transaction is insecure if it sends value to a recipient address outside the expected target set.

> the expected target set under § 2.4;
> whether the value recipient address is inside or outside that set.

> the recipient address has legitimate onchain history consistent with the protocol-recorded purpose (§ 2.11);
> the recipient address resembles a prior user address in a way consistent with address poisoning;
> standard users conducting comparable transactions would send value to this recipient address (§ 2.9).

The Safe's USDT goes, through the diamond, to recipients that the call names. Which addresses those are, and whether they are inside the set, is the open question.

### § 2.4: Expected target set

> The expected target set is the set of economically or permission-relevant target addresses consistent with the user’s established onchain pattern.

> the address that receives value or tokens, is granted approvals or permissions, or otherwise receives economically relevant effects from the transaction;
> not merely an intermediate contract address called by the Safe transaction.

> prior transaction history on the relevant network;
> protocol-recorded purpose, if any (§ 2.11);
> standard user behavior for comparable transactions (§ 2.9).

> A new target address is not automatically outside the expected target set.

The diamond and its facet are intermediate contracts. Judgment 2 held that the targets are a set, which can include the on-chain `depositoryReceiver`, the fee recipients and the destination-chain `bridgeData.receiver`.

### § 3.7 and § 3.8: Ruling standard and ambiguity

> Principle-based rule failure requires a reasonable evidence-grounded Council finding.

> If admissible evidence is genuinely evenly balanced on a material security question, the Council rules the transaction insecure.

> Direct evidence carries the most weight.
> Circumstantial evidence is weighed cumulatively.
> …
> Absence of evidence may be circumstantial evidence, but is not determinative alone.

The receiver fields are payload contents, so they are direct evidence that hasn't been read. The judgments held that neither verdict can rest on them being unread.

## Reasoning

There is no accepted reasoning. The last case, case 5, and the judgments run as follows.

1. **The batch.** The Safe delegate calls MultiSendCallOnly 1.3.0 with two calls of value 0:
   - `approve` of 1000000000 USDT to the diamond, below the Safe's balance of 37282238265;
   - a call to the diamond with selector `0x4c279d6b`.

   The simulation at the Safe block returns, sends no native value and creates no contract (R-4.3; evidence 1, 2, 3).
2. **The diamond is an intermediate.** The diamond is Sourcify-verified `LiFiDiamond`. It delegate calls the Sourcify-verified `LayerSwapFacet` `0x04e0…737a`, whose `0x4c279d6b` is `swapAndStartBridgeTokensViaLayerSwap`. In the trace, the token's `transferFrom` runs from the diamond, from the fee forwarder `0xde2b…bbae` and from the depository `0xe226…594f`. The trace doesn't show their recipients or amounts (§ 2.4; evidence 4, 5).
3. **Who the code pays.** By the facet's verified source, the facet:
   - pays `depositoryReceiver` through the depository's `depositERC20`, which requires a whitelisted receiver;
   - hashes the destination-chain `bridgeData.receiver` into a payload that the immutable `BACKEND_SIGNER` must sign;
   - pays the fee recipients through `forwardERC20Fees`, whose recipients and amounts are call arguments that the signature doesn't cover (§ 2.4; evidence 6).
4. **The Safe's pattern.** The Safe's history is complete through nonce 52.
   - Eleven earlier executions approve the diamond and call it.
   - Of these, nonces 46 and 49 call the same function, with the same data size; nonces 47 and 52 call `startBridgeTokensViaLayerSwap`.
   - In all four, the logs show the tokens going to the diamond and on to `0x2fc6…befe`. Nonces 46 and 49 also paid fees of 175000 and 325000.
   - Nonce 52 sent 1000000000, the amount of this proposal.

   The Safe never paid `0x2fc6…befe` directly (§ 2.4; evidence 7, 8, 9).
5. **Case 3 (insecure) was thrown out** because it rested on the receiver being undecoded, not on evidence that it is a wrong one. The receiver is in the payload, so it is direct evidence that nobody has read (§ 3.8). It also didn't argue which address is the § 2.4 target, and it extended `0x82c7a6da…` (insecure) and `0x6814ad32…` (insecure), which concern known recipients.
6. **Case 5 (secure) was thrown out** because:
   - its verdict was conditional on the same unread field;
   - the fee recipients, which the signature doesn't constrain, weren't shown inside the set;
   - its reason for excluding `bridgeData.receiver`, that the Council reads only the Safe's network, isn't in § 2.8 or § 3.3;
   - it applied `0x6b655b88…` (secure), whose holding on absences followed an identified recipient, to a recipient that isn't identified, against `0x82c7a6da…`'s holding that a Safe's pattern isn't evidence about a recipient.
7. **What the Council must decide.** Judgment 2: "No argument that leaves the fields unread would remove the doubt in either direction." The Council can read the fields by hand, from call 2's data with the facet's verified ABI, and compare them with the calls of nonces 46, 47, 49 and 52:
   - **`depositoryReceiver` is `0x2fc6…befe`, and the fee recipients and `bridgeData.receiver` match the earlier executions'.** The recipients are prior counterparties of this route. Case 5 would then give `secure`. The Council decides whether a recipient reached only through an intermediate counts as the Safe's prior history.
   - **Any of them is another address.** It is a recipient that is new to the Safe. `0x82c7a6da…` (insecure) applies unless address-specific evidence places it inside the set, and case 5 itself would then give `insecure`.
   - **The § 2.4 targets of a bridge deposit.** These are the on-chain `depositoryReceiver`, the fee recipients, and the destination-chain `bridgeData.receiver`. Judgment 2 held that the last isn't excluded by the Charter. This is novel (§ 5.1).

## Material Evidence

The facts of case 5's Material evidence, as `evidence.md` states them.

| # | Fact | Bears on | Source | As of |
| --- | --- | --- | --- | --- |
| 1 | F1: `oracleData` is `0x`, so no protocol-recorded purpose | § 2.11 | request file | Gnosis Chain block 49543895 |
| 2 | F2, F3: a delegate call to MultiSendCallOnly 1.3.0 with two batched calls, `approve` of `0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae` for 1000000000 on `0xdac17f958d2ee523a2206206994597c13d831ec7`, then a call to it with selector `0x4c279d6b`; no refund | R-4.3 | `arbot calls -abi` | Ethereum block 26526868 |
| 3 | F4, F5: the token claims `Tether USD`, `USDT`, 6 decimals; the Safe's balance is 37282238265 and its allowance to the diamond 0; the approval is below the balance and not the maximum (derived) | R-4.3 | `arbot account -spender` | Ethereum block 26526868 |
| 4 | F6, F7, F9, F11: the diamond has code and is verified as `src/LiFiDiamond.sol:LiFiDiamond` (Sourcify, observed 2026-11-30T09:03:45Z; Etherscan agrees); the facet `0x04e051d8e3627a79785f8e210b1d61a877aa737a` is `LayerSwapFacet`, whose `0x4c279d6b` is `swapAndStartBridgeTokensViaLayerSwap` | § 2.4 | `arbot account`, `arbot signatures`, `arbot explorer source` (offchain, after the proposal) | code at Ethereum block 26526868 |
| 5 | F10: the whole transaction returns; `transferFrom` frames run from the diamond, from `0xde2b920506ee931a6a2abdf566526220214fbbae` and from `0xe226e4825cb215abafad98fdd400583eab6a594f`; no native value, no creation; no recipients or amounts shown. Hypothetical | R-4.3, § 2.4 | `arbot simulate -all -trace` | Ethereum block 26526868 |
| 6 | F23 to F28: the verified sources of the facet (`depositoryReceiver`, `refundRecipient`, `bridgeData.receiver`, `BACKEND_SIGNER`, immutable `LAYERSWAP_DEPOSITORY`), the fee forwarder (`forwardERC20Fees`) and the depository (`depositERC20`, whitelist); the match of trace frames to these functions is derived, and frame 20's callee isn't confirmed as `LAYERSWAP_DEPOSITORY` | R-4.3, § 2.4 | `arbot contract-source`, `arbot signatures` (Sourcify, observed 2026-11-30T09:10:12Z to 2026-11-30T09:10:34Z, after the proposal) | code at Ethereum block 26526868 |
| 7 | F12, F15, F16: the facet was created in block 25538213 (2026-07-15T12:59:59Z); the Safe executed nonces 0 to 52, complete; 11 executions approve and call the diamond, of which nonces 46 and 49 use `0x4c279d6b` with 1444 bytes and nonces 47 and 52 use `0xee9e98e0` | § 2.4 | `arbot explorer creation`, `arbot executions -all -calls -abi` (source `event`) | Ethereum block 26526868 |
| 8 | F19: the logs of nonces 46, 49, 47 and 52 show the tokens going from the Safe to the diamond, then 175000 and 325000 to `0xc06ebbefd94032b85424d51906e2a335efae264b` and `0xa34617a9579ab4f85772c4940f2fcf90555e5e56` (nonces 46 and 49), and the rest to `0x2fc617e933a52713247ce25730f6695920b3befe`, including 1000000000 in nonce 52 | § 2.4 | `arbot events` | Ethereum blocks 26002918 to 26298681 |
| 9 | F20, F21, F22: `0x2fc617e933a52713247ce25730f6695920b3befe` has no code and nonce 634884; the Safe never paid it directly (derived); the proposal's trace is consistent with the logs of nonces 46 and 49, but no trace of them was collected (derived) | § 2.4 | `arbot account`, derived | Ethereum block 26526868 |
| 10 | F31, F32, F33: Etherscan's listings of `0x2fc617e933a52713247ce25730f6695920b3befe` are capped and end in 2023 | § 2.4 | `arbot explorer txs`, `arbot explorer tokentx` (offchain, not confirmed onchain) | up to Ethereum block 26526868 |

## Onchain Evidence for Review

| Evidence | Chain | Transaction |
| --- | --- | --- |
| Transaction proposal | Gnosis Chain | [`0x4e50829a5e32bd5e20a8732081d7d47311011667ecba821d917e9bed50ee01b0`](https://gnosisscan.io/tx/0x4e50829a5e32bd5e20a8732081d7d47311011667ecba821d917e9bed50ee01b0) |
| Nonce 46, LayerSwap via the diamond | Ethereum Mainnet | [`0x594b29f06f3e6885eef2e0fb25358c10cce9959d429883b1c65e29e65440a514`](https://etherscan.io/tx/0x594b29f06f3e6885eef2e0fb25358c10cce9959d429883b1c65e29e65440a514) |
| Nonce 47, LayerSwap via the diamond | Ethereum Mainnet | [`0x4a24233c9af380024bb5ba3ddfac80456186b9bf433f94204e2cff4d5750d9f1`](https://etherscan.io/tx/0x4a24233c9af380024bb5ba3ddfac80456186b9bf433f94204e2cff4d5750d9f1) |
| Nonce 49, LayerSwap via the diamond | Ethereum Mainnet | [`0x183e8ef5f065aeffb4544577868ba0397cfbdd55496a41cf991c6abf16906b20`](https://etherscan.io/tx/0x183e8ef5f065aeffb4544577868ba0397cfbdd55496a41cf991c6abf16906b20) |
| Nonce 52, LayerSwap via the diamond | Ethereum Mainnet | [`0x2043e29178d1d49497c5b2e6d8cd5ffe855e24f8967e43130897f3d1157a5cfe`](https://etherscan.io/tx/0x2043e29178d1d49497c5b2e6d8cd5ffe855e24f8967e43130897f3d1157a5cfe) |

| Account | Chain | Address |
| --- | --- | --- |
| Safe | Ethereum Mainnet | [`0x2b33c1ab1fcd2b5f29bb7306ca5f1919ae06fa39`](https://etherscan.io/address/0x2b33c1ab1fcd2b5f29bb7306ca5f1919ae06fa39) |
| MultiSendCallOnly 1.3.0 | Ethereum Mainnet | [`0x40a2accbd92bca938b02010e17a5b8929b49130d`](https://etherscan.io/address/0x40a2accbd92bca938b02010e17a5b8929b49130d) |
| USDT token | Ethereum Mainnet | [`0xdac17f958d2ee523a2206206994597c13d831ec7`](https://etherscan.io/address/0xdac17f958d2ee523a2206206994597c13d831ec7) |
| LI.FI diamond (spender and call target) | Ethereum Mainnet | [`0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae`](https://etherscan.io/address/0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae) |
| `LayerSwapFacet` | Ethereum Mainnet | [`0x04e051d8e3627a79785f8e210b1d61a877aa737a`](https://etherscan.io/address/0x04e051d8e3627a79785f8e210b1d61a877aa737a) |
| `FeeForwarder` in the trace | Ethereum Mainnet | [`0xde2b920506ee931a6a2abdf566526220214fbbae`](https://etherscan.io/address/0xde2b920506ee931a6a2abdf566526220214fbbae) |
| `LayerswapDepository` in the trace | Ethereum Mainnet | [`0xe226e4825cb215abafad98fdd400583eab6a594f`](https://etherscan.io/address/0xe226e4825cb215abafad98fdd400583eab6a594f) |
| Receiver of the earlier executions | Ethereum Mainnet | [`0x2fc617e933a52713247ce25730f6695920b3befe`](https://etherscan.io/address/0x2fc617e933a52713247ce25730f6695920b3befe) |

## Precedents

The last case cited these:

- `0x6b655b88b3e9ea11cdeb69a34b375ad673ac3907670843acc8100c5974c838ed` (secure): applied by case 5 for its holding that only absences stood against the recipient. Judgment 2 held that the holding followed an identified recipient, ZkLighter, named by Lighter's documentation with the Safe as the decoded `_to`. Applying it here, where the recipient is unidentified, is an extension that the case didn't justify.
- `0x82c7a6da326c2d42f853064fa863861fa21e3a7b32fed66de4eb48e231b56aa7` (insecure): a novel recipient is outside the set unless address-specific evidence places it inside, and a Safe's pattern isn't such evidence. It applies if the hand check finds a recipient that is new to the Safe.
- `0x2d0174daa69d7c4d9ad46dd6099e17f069a1f016ae4e797321fda98169e05898` (secure): a swap through Velora's documented router with a zero beneficiary, which pays the output to the Safe. Distinguished: there the beneficiary was stated in the ruling; here the receiver is unread.

Novel fact pattern (§ 5.1): a cross-chain bridge deposit through a diamond, whose recipients are per-call arguments that `arbot` can't decode, by a Safe whose earlier deposits on the same route all reached one receiver. No ruling in the corpus mentions LI.FI or LayerSwap. **Flag for SafeDAO (§ 5.1):**

- which addresses are the § 2.4 targets of a bridge deposit: the on-chain depository receiver, the fee recipients, or the destination-chain receiver;
- whether a recipient that the Safe reached earlier only through an intermediate contract is in its prior history.

## Sentinel Votes

Their reasons decide the disputed rules, but they aren't evidence (§ 2.14).

| Sentinel | Vote | Reason | Cited rules |
| --- | --- | --- | --- |
| [`0xc84a0928632382e75c543acced101b9525027362`](https://gnosisscan.io/address/0xc84a0928632382e75c543acced101b9525027362) | APPROVED | `` | none |
| [`0x6d081448c04d9ef7cf8ecf54207b1931ecc25312`](https://gnosisscan.io/address/0x6d081448c04d9ef7cf8ecf54207b1931ecc25312) | DENIED | `R-4.3` | `R-4.3` |

## Weaknesses and Gaps

- **G1, decisive, open: the call's tuple arguments.**
  - These are `depositoryReceiver`, `refundRecipient`, `bridgeData.receiver` and the destination chain, for this proposal and for nonces 46, 47, 49 and 52.
  - `arbot calls -abi` uses the diamond's ABI, which has no function with this selector.
  - Command: `arbot calls -abi` and `arbot executions -calls -abi` that resolve a diamond's facet ABI and decode tuple fields.
- **G2, decisive, open: the recipients and amounts of the trace's `transferFrom` frames.** These include the fee recipients, which the backend signature doesn't cover. Command: `arbot simulate -trace` with decoded call arguments or logs.
- **G3, G9, open:**
  - the facet's immutable `LAYERSWAP_DEPOSITORY` and `BACKEND_SIGNER`;
  - whether frame 20's callee is that depository;
  - the depository's whitelist and owner.

  Command: a view call or storage read at `safeBlock`.
- **G4, G5, G6, G7, open, not decisive:**
  - who controls `0x2fc6…befe`, and any public flags on it;
  - the text of LI.FI's and LayerSwap's documentation (`arbot source fetch` reports no text, and the fetched pages name no address);
  - a GitHub source reference (no token);
  - standard user behavior.
- **The earlier executions are a pattern of the route, not an identification.** The receiver is supplied per call by the LI.FI backend, and no trace of nonces 46 or 49 was collected.
- **All offchain records post-date the proposal** (§ 3.6).
- **Not disputed:** the approval to the diamond (R-4.4, R-4.5) isn't decided.
- **No conflicts between sources.**

## Recusals

For the Council to complete (§ 5.2).

## Draft Ruling Context

No case was accepted, so there is no draft `context`. Suggested header tags, and the elements the Council's ruling should identify:

```text
---
precedents: 0x6b655b88b3e9ea11cdeb69a34b375ad673ac3907670843acc8100c5974c838ed, 0x82c7a6da326c2d42f853064fa863861fa21e3a7b32fed66de4eb48e231b56aa7, 0x2d0174daa69d7c4d9ad46dd6099e17f069a1f016ae4e797321fda98169e05898
tags: erc20-approval, approve-then-call, multisend-call-only, usdt, lifi-diamond, layerswap, cross-chain-bridge, undecoded-calldata, prior-route-interaction
summary: Safe approves USDT to the LI.FI diamond and bridges via LayerSwapFacet; the depository receiver, fee recipients and destination receiver are undecoded call arguments; earlier LayerSwap deposits all reached one receiver; verdict under R-4.3 for the Council
---

Safe 0x2b33c1ab1fcd2b5f29bb7306ca5f1919ae06fa39 on Ethereum Mainnet (chain ID 1), Charter bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre, rule R-4.3. The Safe approves 1000000000 USDT to the LI.FI diamond 0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae and calls its LayerSwapFacet's swapAndStartBridgeTokensViaLayerSwap. The diamond is an intermediate; the value goes to the call's depositoryReceiver, fee recipients and destination-chain bridgeData.receiver. The Safe's four earlier LayerSwap deposits all reached 0x2fc617e933a52713247ce25730f6695920b3befe. The Council's ruling should state the decoded recipients, whether each is inside the expected target set (§ 2.4), and which of them are targets of a bridge deposit; a recipient new to the Safe without address-specific evidence falls under 0x82c7a6da… (insecure). Novel fact pattern, flagged for SafeDAO (§ 5.1).
```

## Arbitration Record

- **Directory**: `.msgboard/ca755c0345b5/`
- **Classification**: `{"verdict": null}` (unclassified)
- **Charter summary**: copied from `.msgboard/c3f9a39d441f/charter-summary.md`, since `charter.md` is byte-identical (same CID), instead of running `charter-summarizer` again
- **Rounds**:
  - 2 evidence (initial, `evidence-requests-1.md`), plus 2 corrections after oversight;
  - 4 oversight (`oversight-2.md` and `oversight-4.md` found problems; `oversight-3.md` and `oversight-5.md` found the cases honest);
  - 2 judge. The third judgment wasn't used because judgment 2 held that no argument can settle the case while the fields stay unread.
- **Not answered**: the prosecutor's requests 1 and 2 of `evidence-requests-1.md` asked for words of call 2's calldata. That is reading calldata by hand, which the evidence rules forbid, so they are recorded as gap G1.
- **Final files**: `case-5.md`, `oversight-5.md`, `judgment-2.md`, with the earlier judged case `case-3.md` (`judgment-1.md`)
- **Report check**: `arbot check-report`: no findings (0 errors, 0 warnings)
