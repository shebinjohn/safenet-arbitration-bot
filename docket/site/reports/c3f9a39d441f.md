# Draft Ruling: Request c3f9a39d441f

> **Draft for Security Council review.** This report was drafted by `arbot` and its agents, and its verdict was changed by the reviewer. It is not a ruling, and nothing has been submitted onchain. The Council reviews it and rules through the Arbitrator Safe.

> **Reviewer decision.** The agents' accepted case found the transaction `secure` under `R-4.4`, the only rule a sentinel cited, after a reopening to weigh Circle's official documentation. The reviewer changed the verdict to `insecure` on value-target grounds (R-4.3): the batch bridges almost all of the Safe's USDC to a Solana recipient that it has never paid, with no test transfer and no recorded purpose. No sentinel cited R-4.3, so this goes beyond the disputed rule (see "Scope" below). The agents' analysis under R-4.4 follows unchanged, as superseded.

## Verdict

**`insecure`** under `R-4.3` (reviewer decision; the disputed rule is `R-4.4`)

- **Decided by**: the reviewer, overriding the agents' accepted case 12 (`secure` under R-4.4, `judgment-4.md`)
- **Reason**: Call 2 is `depositForBurn` on Circle's CCTP `TokenMessengerV2`. It burns the 788250000 USDC that call 1 approves on Ethereum and has it minted to a mint recipient on destination domain 5, which is Solana in CCTP's numbering. That is a transfer of value to the mint recipient. The Safe has never sent value to it, or bridged anything: none of its 22 executions calls the spender or USDC, and its only USDC transfer is the incoming one it is now bridging out. The proposal records no purpose, and there was no smaller test transfer first. Under R-4.3's factors for novel recipients, nothing places the recipient inside the expected target set (§ 2.4). The evidence is at best evenly balanced, which § 3.8 resolves as `insecure`.
- **Human review**: required. The destination domain comes from the reviewer's decoding of call 2, not from `arbot`, which leaves the call's arguments undecoded (G1). The mint recipient's own history on Solana wasn't examined.
- **Onchain action**: `resolveDispute(0xc3f9a39d441fff84a1e296ebc6d3bbe26188af4d760829996e489d078b295b73, false, context)`, by Gnosis Chain block [49952029](https://gnosisscan.io/block/49952029)

## Reviewer reasoning under R-4.3

> A transaction is insecure if it sends value to a recipient address outside the expected target set.

> the recipient address has legitimate onchain history consistent with the protocol-recorded purpose (§ 2.11);
> the recipient address resembles a prior user address in a way consistent with address poisoning;
> standard users conducting comparable transactions would send value to this recipient address (§ 2.9).

1. **Value goes to a new recipient.** The approval is consumed in the same batch by `depositForBurn`, which by its verified source pulls the USDC from the Safe, burns it, and has it minted to the mint recipient on the destination domain. The spender only carries the value. The recipient of the value is the mint recipient on domain 5 (Solana), per the reviewer's decoding of call 2. (R-4.3; agent facts F39 to F45; G1)
2. **No prior history.** The Safe's history is complete: 22 executions, none of which calls, approves or pays the spender or calls USDC. The Safe has never used CCTP, so it has never sent value to this recipient or to any Solana address. Its only USDC transfer is the incoming 788259610 in block 26488691, and this batch bridges all but 9610 base units of it. (§ 2.4, § 2.8; F13, F14, F16, F17, F22)
3. **No recorded purpose.** `oracleData` is `0x`, so nothing links the recipient to a protocol-recorded purpose (§ 2.11). (F1)
4. **No test transfer.** The Safe sends almost its whole USDC balance in one step to a recipient it has never paid, with no smaller transfer first. The Charter doesn't require a test transfer, but a first-time, near-total send without one is the pattern R-4.3 guards against, and nothing in the evidence shows that standard users would send to this recipient (§ 2.9).
5. **Poisoning can't be ruled out.** The recipient is a Solana key, and the Safe has no prior Solana recipient to compare it with, so neither resemblance nor its absence can be shown.
6. **Weighing (§ 3.8).** The bridge itself is a legitimate, documented Circle flow, and the agents found the spender inside the expected target set. But nothing places the value's recipient inside it. At best the evidence is evenly balanced on that material question, which § 3.8 resolves as `insecure`.

### Scope

The arbitration considers only the rules the sentinels cited. Here that is `R-4.4`, cited by BlockSec. The reviewer's verdict rests on `R-4.3`, which no sentinel cited. The Council can adopt it in either of two ways:

- read R-4.4's "equivalent permissions" as reaching where the approved funds go, which case 12 itself flagged for SafeDAO (§ 5.1);
- decide that R-4.3 is in play.

If the Council keeps to R-4.4 as the agents read it, the agents' analysis below supports `secure`.

## Request

|  |  |
| --- | --- |
| Request ID | `0xc3f9a39d441fff84a1e296ebc6d3bbe26188af4d760829996e489d078b295b73` |
| State | `FROZEN`, frozen in Gnosis Chain block [49468189](https://gnosisscan.io/block/49468189) |
| Deadline | Gnosis Chain block [49952029](https://gnosisscan.io/block/49952029), after which the arbitration can time out |
| Safe | [`0x659e3d25240731415b3f3ceb89d27f1169a66022`](https://etherscan.io/address/0x659e3d25240731415b3f3ceb89d27f1169a66022) on Ethereum Mainnet (chain ID 1), a Safe 1.4.1 with singleton `0x41675c099f32341bf84bfc5382af534df5c7461a` |
| Safe tx hash | `0x2276da91a8869080a838ffcc408bb576f0811615beebde0968d4f02f90032c11`, nonce 22 |
| Proposed | 2026-11-25T21:36:25Z, in Gnosis Chain transaction [`0xdc9e649f01d742d6a68e72cb333bba4d879f7522936e5b5dd820d43522033897`](https://gnosisscan.io/tx/0xdc9e649f01d742d6a68e72cb333bba4d879f7522936e5b5dd820d43522033897) (Gnosis Chain block [49468182](https://gnosisscan.io/block/49468182)) |
| Evidence as of | Ethereum Mainnet block [26494924](https://etherscan.io/block/26494924) (2026-11-25T21:36:23Z), both the Safe block and the Ethereum block |
| Charter version | `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`, referenced by `charter.safenet-gov.eth` at Ethereum Mainnet block 26494924 (§ 2.12) |
| Sentinel votes | 1 approve, 1 deny, 0 unrevealed |
| Disputed rules | `R-4.4`, the only rule this ruling considers |
| Sentinel fee | 400000 of USDC.e (6 decimals, [`0x2a22f9c3b484c3629090feed35f17ff8f88f76f0`](https://gnosisscan.io/address/0x2a22f9c3b484c3629090feed35f17ff8f88f76f0)), bond 800000000, slash amount 400000 per sentinel |

**Status (not evidence, § 3.6).** The Safe Transaction Service names transaction [`0xeebdd31a1fdc8b4f2ccd9474cc681e2cd5ad65238449083c6db9a1cf40bd0a6e`](https://etherscan.io/tx/0xeebdd31a1fdc8b4f2ccd9474cc681e2cd5ad65238449083c6db9a1cf40bd0a6e), in Ethereum block 26496159 at 2026-11-26T01:43:47Z, as an `ExecutionSuccess` of this proposal after the freeze. Its effects aren't evidence.

## Transaction

| Field | Value |
| --- | --- |
| To | [`0x9641d764fc13c8b624c04430c7356c1c7c8102e2`](https://etherscan.io/address/0x9641d764fc13c8b624c04430c7356c1c7c8102e2) (MultiSendCallOnly 1.4.1) |
| Value | 0 wei |
| Operation | `DELEGATECALL` |
| Data | a `multiSend` batch, as `arbot calls` decodes it below |
| Refund | safeTxGas 0, baseGas 0, gasPrice 0, gasToken `0x0000000000000000000000000000000000000000`, refundReceiver `0x0000000000000000000000000000000000000000` |

The batch makes two calls, with no refund call:

| # | To | Value | Operation | Function or data |
| --- | --- | --- | --- | --- |
| 1 | [`0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48`](https://etherscan.io/address/0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48), a token that claims `USD Coin` (`USDC`), 6 decimals | 0 | `CALL` | `approve(0x28b5a0e9c621a5badaa536219b3a228c8168cf5d, 788250000)` |
| 2 | [`0x28b5a0e9c621a5badaa536219b3a228c8168cf5d`](https://etherscan.io/address/0x28b5a0e9c621a5badaa536219b3a228c8168cf5d), the spender | 0 | `CALL` | selector `0x8e0250ee`, undecoded by `arbot` (G1); Sourcify's ABI of the implementation that the trace reaches names it `depositForBurn(uint256,uint32,bytes32,address,bytes32,uint256,uint32)` |

## Agent analysis under R-4.4 (superseded)

The agents' verdict, before the reviewer's change:

**`secure`** under `R-4.4`, the only disputed rule

- **Decided by**: the `prosecutor`'s case 12, accepted by the `judge` in round 4 (`judgment-4.md`)
- **Reason**: The Safe approves 788250000 USDC to the spender [`0x28b5…cf5d`](https://etherscan.io/address/0x28b5a0e9c621a5badaa536219b3a228c8168cf5d), its only authorization target, and then calls it with `depositForBurn` (selector `0x8e0250ee`), whose verified source grants no permission over the Safe's assets.
  - The Safe has no history with the spender. But in the simulation of the transaction on the state at the Safe block, the spender's `burn` call to `TokenMinterV2` and `TokenMinterV2`'s `burn` call to USDC both succeed, and by their verified source each requires a registration: the spender as `TokenMinterV2`'s local token messenger, and `TokenMinterV2` as a USDC minter. This is an onchain-derived link between the token and the spender (F54).
  - Other callers used the spender for the same USDC burn sequence about 21 months before the proposal, confirmed onchain (F56).
  - Circle's documentation lists the spender as `TokenMessengerV2` and describes the approve-then-`depositForBurn` flow. Circle's main site presents that documentation as its own. These pages corroborate the onchain reading.
  - Together these place the spender in the expected target set as the counterparty of the interaction (§ 2.4), as in `0x266a0fe0…` (secure). The lack of history and of a recorded purpose is absence of evidence, which is not determinative alone (§ 3.8).
- **Human review**: required. The evidence summary's `humanReviewReasons`:
  - "G1 and G3 are decisive and open: arguments and effects of the depositForBurn call aren't decoded." The case and the `judge` hold that neither can change the verdict under R-4.4, since no parameter of `depositForBurn` is a permission over the Safe's assets and the mint recipient is a question for R-4.3, which no sentinel cited.
  - "G9 partly filled: Circle's documentation lists the spender as TokenMessengerV2 on Ethereum (F32, F64, offchain, observed after the proposal); round 10 adds an onchain-derived link at safeBlock between USDC, TokenMinterV2 and the spender (F54) and a second Circle domain (F59 to F63); who owns the spender and who runs the documentation domain are still not shown."

  Evidence uncertainty: `medium`, down from `high` before the fourth round. The `detective` suggested no verdict.
- **Onchain action (superseded)**: `resolveDispute(0xc3f9a39d441fff84a1e296ebc6d3bbe26188af4d760829996e489d078b295b73, true, context)`, by Gnosis Chain block [49952029](https://gnosisscan.io/block/49952029)

## Charter Provisions

### `R-4.4`: Authorization-target manipulation: wrong target

> A transaction is insecure if it grants spend authority, operator rights, or equivalent permissions to an address outside the expected target set.

> ERC-20 approvals;
> ERC-721 operators;
> ERC-1155 approval-for-all;
> functionally equivalent permission mechanisms.

> the expected target set under § 2.4;
> whether the authorization target is inside or outside that set.

Call 1 is an ERC-20 approval. The `judge` accepted that the spender is the only authorization target: call 2's parameters are not permissions over the Safe's assets, and the mint recipient is for R-4.3.

### § 2.4: Expected target set

> The expected target set is the set of economically or permission-relevant target addresses consistent with the user’s established onchain pattern.

> prior transaction history on the relevant network;
> protocol-recorded purpose, if any (§ 2.11);
> standard user behavior for comparable transactions (§ 2.9).

> A new target address is not automatically outside the expected target set.
> A contract may be a target address if it is the economically or permission-relevant counterparty of the interaction.
> If ambiguous, the Council applies the Article III ambiguity standard.

The Safe has no history with the spender and no protocol-recorded purpose. The case places the spender in the set as the permission-relevant counterparty of the interaction, by an onchain-derived link at the Safe block between USDC, `TokenMinterV2` and the spender (F54), corroborated by earlier use by others and by Circle's documentation.

### § 2.9: Standard user behavior

> Standard user behavior means what a reasonably informed, non-malicious user would do in a comparable transaction.

The spender was used long before the proposal by other callers as the entry of the same USDC burn sequence (F56, F57), and Circle's flow documentation describes approving USDC for `TokenMessengerV2` and then calling `depositForBurn` (F37, F38).

### § 3.4 and § 3.6: Offchain evidence and non-retroactivity

> Offchain security evidence is admissible if it is public, attributable, and reasonably verifiable.

> source;
> observation time;
> reliability basis.

> The Council must state when later evidence was observed.
> Later evidence may not be treated as if it had been available earlier.

All offchain records were observed after the proposal, on 2026-11-26 and 2026-11-30, and aren't treated as available earlier. The case weighs Circle's pages as corroboration, not as the deciding fact. Their reliability basis is that www.circle.com, which says Circle issues USDC and that CCTP is provided by Circle Technology Services, LLC, presents developers.circle.com as its documentation, and that what they list agrees with the chain (F59 to F63). The deciding facts are onchain reads and a simulation at the Safe block.

### § 3.7 and § 3.8: Ruling standard and ambiguity

> A transaction is secure only if it satisfies all applicable Article IV rules.

> Principle-based rule failure requires a reasonable evidence-grounded Council finding.

> If admissible evidence is genuinely evenly balanced on a material security question, the Council rules the transaction insecure.
> Minor ambiguity that does not materially affect the security determination does not by itself make a transaction insecure.

> Direct evidence carries the most weight.
> Circumstantial evidence is weighed cumulatively.
> No single circumstantial factor is determinative.
> Absence of evidence may be circumstantial evidence, but is not determinative alone.

R-4.4 is principle-based, so failure needs a reasonable evidence-grounded finding. What weighs against the spender is the Safe's lack of history with it and of a recorded purpose: absence of evidence, which isn't determinative alone. The `judge` held that the evidence isn't genuinely evenly balanced unless F54 is discounted, which the case's evidence doesn't support.

### § 5.1: Novel fact patterns

> reason by analogy from the closest rule or precedent;
> state the analogy in the ruling;
> record the ruling as precedent;
> flag the issue for possible amendment by SafeDAO.

The fact pattern is novel, and the ruling reasons by analogy from `0x266a0fe0…` and flags two questions for SafeDAO (see Precedents).

## Agent Reasoning under R-4.4 (superseded)

Case 12's argument, as the `judge` accepted it in judgment 4.

1. **The grant.** The Safe delegate calls MultiSendCallOnly 1.4.1 with two calls of value 0: `approve` of 788250000 USDC to the spender, 9610 base units below the Safe's balance of 788259610, and a call to the spender with selector `0x8e0250ee` (R-4.4; evidence 1, 2, 3).
2. **Who the Safe grants to.** In the whole-transaction simulation at the Safe block, the Safe calls only USDC and the spender, apart from the delegatecall frames that carry the batch. Every other traced call has the spender, or `TokenMinterV2` `0xfd78…d002`, as caller. By the verified Safe-storage properties, the batch changes no Safe setting. So the only grant that the Safe's calls are shown to make is call 1, to the spender (R-4.4; evidence 4, 5).
3. **Call 2 grants no permission, so G1 and G3 don't decide R-4.4.**
   - Called alone with the allowance at 0, call 2 reverts with `ERC20: transfer amount exceeds allowance`, so it draws on call 1's allowance (an inference, not a read of USDC's code).
   - In the verified source of `depositForBurn` in `TokenMessengerV2` `0x555e…3ec8`, which the trace shows the spender delegating to, no parameter is stored or passed on as an allowance, operator right or role over the Safe's assets. The destination caller only limits who may deliver the burn message. The mint recipient is where value ends up, a question for R-4.3, which no sentinel cited.
   - So call 2's undecoded arguments (G1) and the traced calls' names and arguments (G3) can't change the verdict under R-4.4 (R-4.4; evidence 6, 7, 13).
4. **No history, no recorded purpose.** The Safe's 22 executions never call, approve or pay the spender or call USDC. It has exchanged no ERC-20 transfer with the spender, and its only USDC transfer is an incoming one of 788259610. `oracleData` is `0x`. Both considerations are neutral, since "A new target address is not automatically outside the expected target set" (§ 2.4; evidence 8, 9, 10).
5. **The onchain link between the token and the spender, which doesn't depend on any page (§ 2.4, § 2.8).** In the simulation on the state at the Safe block, every frame from depth 2 on returns without error. That includes `0x9dc29fac` from the spender to `TokenMinterV2`, `0x42966c68` from `TokenMinterV2` to USDC, and USDC's delegatecall of it to `0x4350…02dd`.
   - By the verified source, `TokenMinterV2`'s `burn(address,uint256)` requires its caller to be its registered `localTokenMessenger`, and USDC's `burn(uint256)` requires its caller to be a minter, not blacklisted, with the token not paused.
   - So, derived and on F54's stated premises: in the simulated state at the Safe block, the spender was `TokenMinterV2`'s registered local token messenger and `TokenMinterV2` a minter of USDC.
   - This is a reading of a simulation, not a storage read, and it doesn't say who owns or controls either contract (evidence 15, 16, 17).
6. **Earlier use by others (§ 2.9).**
   - Transaction `0x087a…56f3`, in block 21876192 at 2025-02-18T22:18:23Z, about 21 months before the proposal, called the spender. `arbot` read its logs onchain: USDC moved from the caller to `TokenMinterV2` and was burned, in the order of the simulation's frames.
   - Etherscan's listing of `TokenMinterV2`'s transfers, capped and not confirmed onchain, shows 4999 USDC burns. The case gives the listing little weight and rests the point on the confirmed transaction.
   - The Safe is not a party to any of them (evidence 18, 19).
7. **Common creation.** The spender, `TokenMinterV2` and `MessageTransmitterV2` have the same creator and factory and were created within 2 minutes on 2025-02-11. The evidence doesn't say who the creator is (evidence 20).
8. **Circle's documentation, as corroboration (§ 3.3, § 3.4).**
   - What the developers.circle.com pages show: they list the spender as `TokenMessengerV2`, `0xfd78…d002` as `TokenMinterV2` and the USDC token for Ethereum, and describe approving USDC for `TokenMessengerV2` and then calling `depositForBurn` (evidence 11, 12).
   - Their reliability basis: pages on www.circle.com say Circle issues USDC and that CCTP is provided by Circle Technology Services, LLC. They link to developers.circle.com as their documentation and list the same USDC address, and developers.circle.com links back (evidence 21).
   - Their limits: the evidence doesn't show who operates developers.circle.com, and every page was observed after the proposal (§ 3.6). The case relies on the chain facts first and on the pages as agreeing with them.
9. **Weighing (§ 3.7, § 3.8).** For the spender being inside the set are:
   - the onchain-derived link;
   - the confirmed earlier use by others;
   - the verified function that call 2 uses;
   - an approval sized to the Safe's balance and consumed by call 2;
   - the corroborating documentation;
   - the common creation.

   Against it are the lack of history and of a recorded purpose, which are absence of evidence, and offchain records observed after the proposal. The `judge` held that a Council could find the evidence evenly balanced only by discounting F54, which the record takes as accurate. On this evidence the spender is the permission-relevant counterparty of the interaction, inside the expected target set, and the transaction is `secure` under R-4.4.

## Material Evidence

The facts of case 12's Material evidence, as `evidence.md` states them.

| # | Fact | Bears on | Source | As of |
| --- | --- | --- | --- | --- |
| 1 | F2: a delegate call to MultiSendCallOnly 1.4.1 `0x9641d764fc13c8b624c04430c7356c1c7c8102e2` with two batched calls, `approve` on USDC, then a call to the spender with selector `0x8e0250ee`; no refund | R-4.4 | `arbot calls -abi` | Ethereum block 26494924 |
| 2 | F3: call 1 is `approve(address,uint256)` on `0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48`, spender `0x28b5a0e9c621a5badaa536219b3a228c8168cf5d`, amount 788250000 | R-4.4 | `arbot calls -abi` | Ethereum block 26494924 |
| 3 | F4, F5: the token claims `USD Coin`, `USDC`, 6 decimals; the Safe's balance is 788259610, its allowance to the spender 0; the approval is 9610 base units below the balance (derived) | R-4.4 | `arbot account -spender` | Ethereum block 26494924 |
| 4 | F7: Sourcify verifies the spender as `AdminUpgradableProxy`, an exact match, whose ABI lacks `0x8e0250ee` | § 2.4 | `arbot signatures` (Sourcify, observed 2026-11-26T08:42:42Z) | code at Ethereum block 26494924 |
| 5 | F8, F23: the simulation succeeds; the spender delegatecalls `0x555e272506c06e7e559d57418563742afe363ec8`, which calls USDC (`0x23b872dd`), `0xfd78ee919681417d192449715b2594ab58f5d002` (`0x9dc29fac`, which calls USDC with `0x42966c68`) and `0x81d40f21f12a8f0e3252bccb954d722d4c464b64` (`0x14b157ab`); the Safe calls only USDC and the spender. Names and arguments undecoded. Hypothetical | R-4.4 | `arbot simulate -all -trace` | Ethereum block 26494924 |
| 6 | F9, F10, F20, F26: Sourcify verifies `0x555e…3ec8` as `TokenMessengerV2`, with `0x8e0250ee` as `depositForBurn(uint256,uint32,bytes32,address,bytes32,uint256,uint32)`, `0xfd78…d002` as `TokenMinterV2` (observed 2026-11-26T08:53:11Z) and `0xa30c41865729c248067704d4db9f38385cbe1186` as `MessageTransmitterV2`; Etherscan verifies `0x555e…3ec8` as `TokenMessengerV2`, not a proxy | R-4.4 | `arbot signatures`, `arbot explorer source` (offchain, observed after the proposal) | code at Ethereum block 26494924 |
| 7 | F24: call 2 alone, with the allowance at 0, reverts with `ERC20: transfer amount exceeds allowance`. Hypothetical | R-4.4 | `arbot simulate -call 2` (observed 2026-11-26T09:03:16Z) | Ethereum block 26494924 |
| 8 | F13, F14: the Safe executed nonces 0 to 21, complete; none of the 22 executions calls, approves or pays the spender or calls USDC (derived) | § 2.4 | `arbot executions -all -calls` (Safe Transaction Service, each execution confirmed onchain) | Ethereum block 26494924 |
| 9 | F16: no ERC-20 transfer between the Safe and the spender | § 2.4 | `arbot transfers -all` | Ethereum block 26494924 |
| 10 | F1, F17, F22: `oracleData` is `0x`; the Safe's only USDC transfer is an incoming one of 788259610 in block 26488691 (derived) | § 2.4, § 2.11 | request file, `arbot transfers -all -in` | Ethereum block 26494924 |
| 11 | F32, F33, F64: Circle's page of CCTP contract addresses lists `Ethereum 0 0x28b5a0e9C621a5BadaA536219b3a228C8168cf5d` under `TokenMessengerV2`, and `0x81D40F21F12A8F0E3252Bccb954D722d4c464B64` and `0xfd78EE919681417d192449715b2594ab58f5D002` under `MessageTransmitterV2` and `TokenMinterV2`; it changed since and still lists them | § 2.4, § 3.4 | `arbot source fetch` (https://developers.circle.com/cctp/references/contract-addresses, SHA-256 `70fe58df99270b2920fbc3595fa4df9fb412cc96c059b22f6bd64d88bb951c87` observed 2026-11-26T09:06:23Z, and `2d537351a91a46e9c033997c3c4d383a8c8ba224065f700ba008cf2ad73f944a` observed 2026-11-30T09:04:27Z, after the proposal) | offchain |
| 12 | F36, F37, F38: a page on the same domain lists `Ethereum` \| `0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48`; another describes `3.1. Approve USDC` for `TokenMessengerV2` and `3.2. Burn USDC` with `depositForBurn`, on Ethereum Sepolia; a third describes `depositForBurn` | § 2.4, § 2.9, § 3.4 | `arbot source fetch` (observed 2026-11-26T09:23:03Z, 09:23:24Z, 09:23:36Z, after the proposal) | offchain |
| 13 | F39 to F45: the verified source of `depositForBurn` and the burn and message paths; per the case's reading (derived), no parameter is stored or passed on as an allowance or role over the Safe's assets | R-4.4 | `arbot contract-source` (Sourcify, observed 2026-11-26T09:23:47Z to 09:24:57Z) | code at Ethereum block 26494924 |
| 14 | F46, F47: no `arbot` command decodes call 2 with the implementation's ABI, or reads the spender's implementation or admin slot | R-4.4, § 2.4 | `arbot` usage | n/a |
| 15 | F48 to F52: Sourcify verifies USDC's implementation `0x43506849d7c04f9138d1a2050bbf3a0c054402dd` as `FiatTokenV2_2` (observed 2026-11-30T09:01:12Z) and `TokenMinterV2` (observed 2026-11-30T09:01:27Z), each the account's code at the Safe block; USDC's `burn(uint256)` needs a minter that is not blacklisted, with the token not paused; `TokenMinterV2`'s `burn(address,uint256)` needs its registered `localTokenMessenger` | § 2.4 | `arbot signatures`, `arbot contract-source` (offchain, observed after the proposal) | code at Ethereum block 26494924 |
| 16 | F53: the whole-transaction simulation, rerun: every frame from depth 2 on has no error, including `0x9dc29fac` from the spender to `TokenMinterV2` and `0x42966c68` from `TokenMinterV2` to USDC. Hypothetical | § 2.4 | `arbot simulate -all -trace` | Ethereum block 26494924 |
| 17 | F54 (derived from F48, F49, F51, F52, F53): in the simulated state at the Safe block the spender was `TokenMinterV2`'s registered local token messenger and `TokenMinterV2` a minter of USDC, on the premises F54 states; a reading of a simulation, not a storage read; it doesn't say who owns or controls them | § 2.4, § 2.8 | derived | Ethereum block 26494924 |
| 18 | F56: transaction `0x087a2ffa45c8b44e9ae37dca7f5650a05c4e826ef3630499f3834f0aaad956f3`, from `0x75275aff2d01699d922f045b69ed291311209738` to the spender, succeeded; its logs show USDC moved to `TokenMinterV2` and burned. The Safe is not a party | § 2.9 | `arbot events` (onchain) | Ethereum block 21876192 (2025-02-18T22:18:23Z) |
| 19 | F55, F57: Etherscan's listing of `TokenMinterV2`'s transfers, capped at 10000 and not confirmed onchain, has 4999 USDC burns (derived counts); derived, the spender was used before the proposal, by others, as the entry of that burn sequence | § 2.9 | `arbot explorer tokentx` (Etherscan, observed 2026-11-30T09:01:44Z) | up to Ethereum block 26494924 |
| 20 | F58: the spender, `TokenMinterV2` and `MessageTransmitterV2` have the same creator `0xadb384f7fa7486422051d2a896417eaab9e5a9d1` and factory `0xe7b84d8846c96bb83155da5537625c75e42d6e42`, created on 2025-02-11 within 2 minutes (derived); receipts confirmed onchain, factory not checked; who they are isn't shown | § 2.4 | `arbot explorer creation` (Etherscan, observed 2026-11-30T09:02:03Z and later) | Ethereum blocks 21819723 to 21819733 |
| 21 | F59 to F63: https://www.circle.com/cross-chain-transfer-protocol says CCTP is `provided by Circle Technology Services, LLC` (observed 2026-11-30T09:02:24Z); https://www.circle.com/usdc says `Circle, the issuer of USDC` (observed 2026-11-30T09:02:21Z); https://www.circle.com/multi-chain-usdc/ethereum lists the USDC address (observed 2026-11-30T09:03:05Z); https://developers.circle.com/stablecoins/what-is-usdc has `issued by Circle` as its meta description (observed 2026-11-30T09:02:34Z); each domain links to the other (derived, F63), which doesn't show who operates developers.circle.com | § 3.4 | `arbot source fetch` (offchain, after the proposal) | offchain |

## Onchain Evidence for Review

| Evidence | Chain | Transaction |
| --- | --- | --- |
| Transaction proposal | Gnosis Chain | [`0xdc9e649f01d742d6a68e72cb333bba4d879f7522936e5b5dd820d43522033897`](https://gnosisscan.io/tx/0xdc9e649f01d742d6a68e72cb333bba4d879f7522936e5b5dd820d43522033897) |
| The Safe's creation | Ethereum Mainnet | [`0xcbbf2b00a04f256fc99ba21cee3b6c9b8c679c3a0a415fcb2cea6be5431e4618`](https://etherscan.io/tx/0xcbbf2b00a04f256fc99ba21cee3b6c9b8c679c3a0a415fcb2cea6be5431e4618) |
| Earlier use of the spender by another caller, a USDC burn through `TokenMinterV2` (F56) | Ethereum Mainnet | [`0x087a2ffa45c8b44e9ae37dca7f5650a05c4e826ef3630499f3834f0aaad956f3`](https://etherscan.io/tx/0x087a2ffa45c8b44e9ae37dca7f5650a05c4e826ef3630499f3834f0aaad956f3) |
| Creation of `TokenMinterV2` (F58) | Ethereum Mainnet | [`0xaa23f0c21096ed7a41187cb9184bb121accff50bfa5dae7637ae79748bbfc326`](https://etherscan.io/tx/0xaa23f0c21096ed7a41187cb9184bb121accff50bfa5dae7637ae79748bbfc326) |
| Creation of the spender (F11, F58) | Ethereum Mainnet | [`0x790ed794d50247273bdc386279972cb8bd05fb0d92eda2ddf496e9d20681a6f5`](https://etherscan.io/tx/0x790ed794d50247273bdc386279972cb8bd05fb0d92eda2ddf496e9d20681a6f5) |
| Execution of this transaction, after the freeze (status only, not evidence, § 3.6) | Ethereum Mainnet | [`0xeebdd31a1fdc8b4f2ccd9474cc681e2cd5ad65238449083c6db9a1cf40bd0a6e`](https://etherscan.io/tx/0xeebdd31a1fdc8b4f2ccd9474cc681e2cd5ad65238449083c6db9a1cf40bd0a6e) |

| Account | Chain | Address |
| --- | --- | --- |
| Safe | Ethereum Mainnet | [`0x659e3d25240731415b3f3ceb89d27f1169a66022`](https://etherscan.io/address/0x659e3d25240731415b3f3ceb89d27f1169a66022) |
| MultiSendCallOnly 1.4.1 | Ethereum Mainnet | [`0x9641d764fc13c8b624c04430c7356c1c7c8102e2`](https://etherscan.io/address/0x9641d764fc13c8b624c04430c7356c1c7c8102e2) |
| USDC token | Ethereum Mainnet | [`0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48`](https://etherscan.io/address/0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48) |
| Spender (`AdminUpgradableProxy`, listed as `TokenMessengerV2`) | Ethereum Mainnet | [`0x28b5a0e9c621a5badaa536219b3a228c8168cf5d`](https://etherscan.io/address/0x28b5a0e9c621a5badaa536219b3a228c8168cf5d) |
| Implementation in the trace (`TokenMessengerV2`) | Ethereum Mainnet | [`0x555e272506c06e7e559d57418563742afe363ec8`](https://etherscan.io/address/0x555e272506c06e7e559d57418563742afe363ec8) |
| `TokenMinterV2` | Ethereum Mainnet | [`0xfd78ee919681417d192449715b2594ab58f5d002`](https://etherscan.io/address/0xfd78ee919681417d192449715b2594ab58f5d002) |
| Proxy listed as `MessageTransmitterV2` | Ethereum Mainnet | [`0x81d40f21f12a8f0e3252bccb954d722d4c464b64`](https://etherscan.io/address/0x81d40f21f12a8f0e3252bccb954d722d4c464b64) |
| Its implementation in the trace (`MessageTransmitterV2`) | Ethereum Mainnet | [`0xa30c41865729c248067704d4db9f38385cbe1186`](https://etherscan.io/address/0xa30c41865729c248067704d4db9f38385cbe1186) |
| USDC implementation in the trace (`FiatTokenV2_2`) | Ethereum Mainnet | [`0x43506849d7c04f9138d1a2050bbf3a0c054402dd`](https://etherscan.io/address/0x43506849d7c04f9138d1a2050bbf3a0c054402dd) |
| Common creator of the spender, `TokenMinterV2` and `MessageTransmitterV2` | Ethereum Mainnet | [`0xadb384f7fa7486422051d2a896417eaab9e5a9d1`](https://etherscan.io/address/0xadb384f7fa7486422051d2a896417eaab9e5a9d1) |
| Sender of the Safe's USDC | Ethereum Mainnet | [`0x1c727a55ea3c11b0ab7d3a361fe0f3c47ce6de5d`](https://etherscan.io/address/0x1c727a55ea3c11b0ab7d3a361fe0f3c47ce6de5d) |

## Precedents (agent analysis)

- `0x266a0fe0dd9d80d2e8e922639f557433d72fa79a876a16e419fbb6d1be87690c` (secure): applied, the closest ruling. A standalone approval of a Pendle principal token to a spender with no Safe history was held within the set "as the documented counterparty of the approved token's protocol (§ 2.4, § 2.9)". There the token's own creation transaction logged `Approval` events naming the spender, Sourcify verified it, and documentation observed after that proposal identified it. The `judge` held this case matches it: an onchain link between token and spender, plus documentation observed after the proposal. The onchain link here, F54, is derived from a simulation rather than a log of the token naming the spender, so it is weaker.
- `0xa2e204cf4cfd5dc85a9a268e78307027255ec72fd5436775b4e87dae2861386c` (secure): applied for published attributions identifying a verified spender and placing it within the set. Distinguished: there a registry listing that predated the proposal was a further published attribution, and the amount followed an earlier approve-then-use pattern. Here the second support is onchain-derived and of a different kind (F54, F56), and the Safe has no such pattern.
- `0xa1d41dbda94d48dff2943eedb6e02bf63935778b8069e616c1baa70b5903469e` (secure): cited only for treating an approval followed by a call to its spender in one batch as the interaction's counterparty relationship. Distinguished: that Safe had followed the same pattern before.

Novel fact pattern (§ 5.1): a batch that approves USDC to a spender the Safe has never used and then calls it. The link between token and spender is an onchain-derived reading of a simulation at the Safe block, with confirmed earlier use by others, and the documentation corroborates it. The case reasons by analogy from `0x266a0fe0…` and `0xa2e204cf…`. **Flag for SafeDAO (§ 5.1):**

- whether R-4.4 reaches the parameters of a documented function call that follows an approval, such as a destination caller, or leaves value recipients to R-4.3;
- whether a link between token and spender derived from a simulation of the state at the Safe block, with earlier use of the spender by others, places a spender with no Safe history in the expected target set.

## Sentinel Votes

Their reasons decide the disputed rules, but they aren't evidence (§ 2.14).

| Sentinel | Vote | Reason | Cited rules |
| --- | --- | --- | --- |
| [`0xc84a0928632382e75c543acced101b9525027362`](https://gnosisscan.io/address/0xc84a0928632382e75c543acced101b9525027362) | DENIED | `R-4.4` | `R-4.4` |
| [`0x6d081448c04d9ef7cf8ecf54207b1931ecc25312`](https://gnosisscan.io/address/0x6d081448c04d9ef7cf8ecf54207b1931ecc25312) | APPROVED | `` | none |

## Weaknesses and Gaps

- **The main exposure: F54 is a derived reading of a simulation.** It holds on its premises: that the traced frames run the code of F48 and F51, and that a reverting frame shows its error, as the wrapper frames do. It is hypothetical, on the state at the Safe block, not what the transaction did. No `arbot` command reads `localTokenMessenger()`, `isMinter(address)`, `owner()` or the master minter at the Safe block (F47, F50, F52); a direct storage read would settle it. A Council that finds F54 too indirect, and gives the pages little weight, could find the evidence evenly balanced, which would make the transaction `insecure` under § 3.8.
- **G9, not decisive, partly open: who stands behind the documentation and the contracts.** The evidence doesn't show who operates developers.circle.com (no registrant or DNS data), who owns the spender or `TokenMinterV2`, or who the common creator is (F58, F63, G2). The cross-links between www.circle.com and developers.circle.com show that the two domains point to each other, not who runs them. Every offchain record was observed after the proposal (§ 3.6). No fetched file of Circle's GitHub names the mainnet addresses (F65, not adverse). github.com pages returned 403 to the `detective`, so commit pages weren't read.
- **G1 and G3, not decisive under R-4.4, open.** Call 2's values and the traced calls' names and arguments aren't decoded (F46, F23). The evidence summary marks them `decisive`; the case and the `judge` hold that they can't change the R-4.4 verdict, since no `depositForBurn` parameter is a permission over the Safe's assets. They stay open for R-4.3, which isn't disputed. Command: decoding a call with a proxy implementation's verified ABI, such as `arbot calls -abi` that follows the implementation, and `arbot simulate -trace` with decoded calls.
- **G2, not decisive, open: the spender's implementation and admin.** These weren't read from storage (F47). The implementation rests on the trace, and the source reading covers only the implementation the trace reached. If the admin is an unrelated party who can change the implementation, a grant to the proxy could become a grant to other code; no evidence suggests it. Command: reading storage slots, such as a proxy's implementation and admin slots, at `safeBlock`.
- **Earlier use is by others.** F56 shows one confirmed transaction by another caller. F55's listing is capped, offchain and not confirmed onchain, and has no stated reliability basis, so the ruling rests F57 on F56 (judgment 4's note).
- **G4, G5, G6, G7, G8, G10, open, not decisive.** These cover:
  - capped Etherscan listings without a block range;
  - public labels and flags;
  - offchain-signed permits;
  - standard user behavior beyond the record;
  - module executions (none enabled);
  - the USDC sender's later history.
- **Not disputed:** whether the approval is functionally unlimited (R-4.5), who receives the minted value (R-4.3), and a compromised target (R-4.6) aren't decided.
- **No conflicts between sources.**

## Recusals

For the Council to complete (§ 5.2).

## Draft Ruling Context

```text
---
precedents: -
tags: erc20-approval, approve-then-call, usdc, cctp, cross-chain-burn, solana, first-time-recipient, no-test-transfer, no-prior-history, value-target
summary: Safe approves USDC to CCTP TokenMessengerV2 and calls depositForBurn to a Solana recipient it never paid, with no test transfer or recorded purpose; insecure under R-4.3 (reviewer decision; R-4.4 was the disputed rule)
---

Safe 0x659e3d25240731415b3f3ceb89d27f1169a66022 on Ethereum Mainnet (chain ID 1), Charter bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre, rule R-4.3. In one MultiSendCallOnly 1.4.1 batch the Safe approves 788250000 USDC (0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48) to Circle's CCTP TokenMessengerV2 0x28b5a0e9c621a5badaa536219b3a228c8168cf5d and calls depositForBurn, which burns the USDC and mints it to a recipient on destination domain 5 (Solana). The Safe's 22 earlier executions never call the spender or USDC, so it has never sent value to this recipient. Its only USDC is the 788259610 it received in block 26488691, almost all of which it bridges, with no test transfer and no recorded purpose. Nothing places the recipient inside the expected target set (§ 2.4, § 2.9), and the evidence is at best evenly balanced, so the transaction is insecure (§ 3.8). The disputed rule was R-4.4, under which the spender itself was found inside the expected target set; the Council applies R-4.3 to the value recipient.
```

## Arbitration Record

- **Directory**: `.msgboard/c3f9a39d441f/`
- **Classification**: `{"verdict": null}` (unclassified)
- **Rounds**: 4 evidence (initial, `evidence-requests-4.md`, `evidence-requests-7.md`, and `evidence-requests-10.md` for the reopening), 9 oversight (7 before the reopening; `oversight-11.md` found problems, `oversight-12.md` found the case honest), 4 judge
- **Final files**: `case-12.md`, `oversight-12.md`, `judgment-4.md`, with the earlier judged cases `case-3.md` (`judgment-1.md`), `case-6.md` (`judgment-2.md`) and `case-9.md` (`judgment-3.md`)
- **Reopening**: the user asked to look into Circle's official developer documentation as evidence. `www.circle.com` and `circle.com` were added to `sources.allow` for this round.
- **Reviewer change**: verdict changed from `secure` (R-4.4, case 12) to `insecure` (R-4.3) at the user's request on 2026-12-03. The agents' report is kept as `report-agent-r44.md`.
- **Report check**: `arbot check-report`: no findings (0 errors, 0 warnings)
