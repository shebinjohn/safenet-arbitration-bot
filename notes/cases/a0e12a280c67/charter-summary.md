# Charter Summary

## Version
- IPFS CID: `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`, referenced by `charter.safenet-gov.eth` at Ethereum block 26551277 (as given; the Charter text does not state them). The version in effect at proposal time governs (§ 2.12, § 3.6, § 5.4).

## Scope
- Networks: Ethereum Mainnet (1), Arbitrum One (42161), Gnosis Chain (100); Article IV rules other than R-4.0 apply only there (Art. I Networks).
- Safe: official Safe singleton 1.3.0, 1.4.1, 1.5.0 and proxy 1.0.0, 1.1.1, 1.3.0, 1.4.1, 1.5.0, verified by official deployment and code, not `VERSION()` (§ 2.1).
- Out of scope: a request outside the Article I security scope; an unlisted network or non-Safe is NOT out of scope but insecure under R-4.0 (§ 3.9). Out of scope is not a security ruling (§ 2.13).

## Outcomes
- In-scope ruling is only `secure` or `insecure`; no `unknown` (§ 2.13, § 3.9, § 6.2).
- Secure only if all applicable Article IV rules are satisfied; failing any makes it insecure (§ 3.7). Deterministic failure by direct application; principle-based failure needs a reasonable evidence-grounded finding (§ 3.7).
- Ambiguity: evenly balanced evidence on a material security question means insecure; minor ambiguity does not (§ 3.8). Direct evidence weighs most; circumstantial is cumulative; absence of evidence is not determinative alone (§ 3.8).
- Ruling must be submitted within four weeks of arbitration start, else the protocol fallback applies (§ 2.17, § 6.3).

## Evidence
- Admissible: onchain data at proposal time (§ 2.8), protocol-recorded purpose (§ 2.11, highest weight), public attributable verifiable offchain context, public offchain security evidence (§ 3.3, § 3.4).
- Offchain security evidence may postdate proposal if available before the ruling; the Council must state source, observation time, reliability basis and when later evidence was observed (§ 3.4, § 3.6, § 2.7).
- Excluded: private or unverifiable user-intent claims, after-the-fact statements, private messages, unverifiable application-layer claims (§ 3.5, § 2.9, § 2.11).

## Rules
| Rule | Type | Summary |
|---|---|---|
| R-4.0 | Deterministic | Insecure if chain ID is not a listed network or the Safe address is not a Safe (§ 2.1) at proposal time; applies on any network. |
| R-4.1 | Deterministic | Insecure if it modifies any Safe setting (§ 2.10); exceptions only for non-batched multisig `execTransaction` to the Safe, CALL, value 0, of `disableModule` or `setFallbackHandler` with zero address. |
| R-4.2 | Deterministic | Insecure if a delegatecall changes any Safe storage slot; exception only for the `signedMessages` mapping; passing does not preclude other rules. |
| R-4.3 | Principle-based | Insecure if it sends value to a recipient outside the expected target set (§ 2.4); novel recipients weighed on history, address poisoning resemblance, standard user behavior. |
| R-4.4 | Principle-based | Insecure if it grants spend authority, operator rights, or equivalent permissions to an address outside the expected target set (§ 2.4). Applies to ERC-20 approvals, ERC-721 operators, ERC-1155 approval-for-all, and functionally equivalent permission mechanisms. Council checks the expected target set under § 2.4 and whether the authorization target is inside or outside it; authorization to an address outside it is insecure. |
| R-4.5 | Principle-based | Insecure if it grants a functionally unlimited approval (§ 2.5); max `uint256` ERC-20 approval fails immediately. |
| R-4.6 | Principle-based | Insecure if it interacts with a target that admissible evidence reasonably shows is malicious, compromised, exploited, or high-risk before the ruling (§ 2.6, § 2.7). |

Part B (R-4.3 to R-4.6) is principle-based: apply Article II definitions, the § 3.8 ambiguity standard, and § 5.1 precedent (Art. IV Part B).

## Precedent
- Prior rulings are rebuttable precedent for materially similar cases; identify the closest one, apply it unless distinguishable or departure is justified under § 6.4; precedent cannot override the Charter (§ 5.1, § 6.4).
- Novel fact patterns: reason by analogy, state it, record as precedent, flag for SafeDAO (§ 5.1). Only SafeDAO codifies precedent (§ 5.3).
- Ruling explanation must identify Safe and network, Charter version, at least one rule ID and precedent applied, material evidence, recusals, and the reason (§ 5.2). Offchain indexes are informational only (§ 5.2).

## Other provisions
- § 2.4 Expected target set: the set of economically or permission-relevant target addresses consistent with the user's established onchain pattern.
- § 2.4 Target address: the address that receives value or tokens, is granted approvals or permissions, or otherwise receives economically relevant effects; not merely an intermediate contract the Safe transaction calls.
- § 2.4 Council considers prior transaction history on the relevant network, protocol-recorded purpose (§ 2.11), and standard user behavior for comparable transactions (§ 2.9).
- § 2.4 Notes: a new target address is not automatically outside the set; a contract may be a target if it is the economically or permission-relevant counterparty; if ambiguous, apply the Article III ambiguity standard (§ 3.8).
- Other: § 2.14 insecure votes cite rule IDs, reasons are unvalidated; § 2.5 defines functionally unlimited approvals; § 3.2 objective intent standard; § 2.18 Guard announcement calls are auto-allowed; a transaction in arbitration is never eligible for attestation (Art. I, § 6.5).
