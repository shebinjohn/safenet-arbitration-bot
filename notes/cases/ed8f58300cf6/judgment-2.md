# Judgment 2: request 0xed8f58300cf691ec1a5a21aa4ce3d877553d8cdc55fd90c1fc4355701f023399

## Decision

**Thrown out.** The case argues `insecure` under `R-4.3`, the only disputed rule, by § 3.8's ambiguity standard.

These parts of the case hold, and need no change:

- It rules under `R-4.3` only, as `disputed-rules.md` says.
- It names the recipient `0x93f96d…47aa` as the target address and the token as an intermediate contract (§ 2.4).
- It leaves out the execution after `safeBlock` (§ 3.6).
- It quotes R-4.3, § 2.4 and § 3.8 correctly.
- It handles the code and address-poisoning factors as 0x6814ad32… and 0x82c7a6da… hold.
- It identifies everything that § 5.2 requires.

Defects of judgment 1 that are cured or no longer apply:

- Reason 1 concerned the `secure` verdict's unproven premise, so it no longer applies as such. The evidence that it asked for is now in the record: whether the owner's history is that of a relayer for unrelated Safes or of one operation (step 5, F25 to F28). The creation (F16) and the transfer of the same token (F30 a) are now confirmed onchain.
- Reason 3 is cured. The case describes 0x298149bb… as its file records it.
- Reason 4 no longer applies. The case follows 0x8b83aa12… on owner overlap.
- Reason 5 is cured. The standard-user factor is neutral, following 0x6814ad32….
- Reason 6 is cured as to labelling, since G5 is now marked decisive. Reason 6 below shows how this now cuts against the new verdict.
- Reason 7 is cured by F31's reliability basis.
- Reason 8 is cured. The date of the `execTransaction` sent by `0x37869046…` is now stated correctly.

Judgment 1 said that the case's concessions "point to `insecure`". That rested on the open possibility that the owner's address is "a general-purpose deployer or relayer that serves several users". The new record addresses that possibility, and the case finds that "the evidence points away from it". So judgment 1's reason 2 doesn't carry an `insecure` verdict by itself on this record. The case must show an even balance on the evidence that it now has.

## Reasons

1. **The case's own premises and findings contradict its finding of even balance (Argument steps 3, 5 and 7; § 3.8, § 3.7, § 2.4, R-4.3).**
   - § 3.8 makes a transaction insecure only if the evidence is "genuinely evenly balanced on a material security question". Minor ambiguity is not enough.
   - The case adopts 0x6814ad32…'s material question: "whether the funds go to the user's own account or to an address unrelated to the user" (step 7).
   - Its own words answer that question:
     - Step 3 holds that "the user's established onchain pattern can only be read from the owner's address … whoever holds the key". It calls this "a consequence of the Safe's configuration, not an assumption".
     - Step 7 holds that "the evidence settles that the recipient is not unrelated to the owner's address".
     - Step 7 also holds that "a finding that the recipient is outside the set would not be reasonable on this record".
   - A record on which one side's finding is not reasonable is not evenly balanced. It tips one way.
   - *Cure:* reconcile the finding with steps 3 and 7, and point to admissible evidence that actually points toward an unrelated recipient. As the case stands, its premises point to `secure`, not to an even balance.

2. **The verdict turns on a question that § 2.4 doesn't ask, and departs from precedent without explanation (Argument step 7; § 2.4, § 5.1, § 6.4).**
   - Having conceded that the recipient is related, the case moves to another question: "none shows that the user … controls the recipient". It also counts against the set that the owner's address "cannot move the recipient's funds alone".
   - § 2.4 asks whether a target is "consistent with the user's established onchain pattern", not whether the user controls it. The precedents the case cites don't ask about control either:
     - 0x8b83aa12… placed a recipient in the set as a prior counterparty "whoever controls it".
     - 0x3d837c9e… held that "who controls the recipient is unknown, which is absence of evidence and not determinative".
     - 0x298149bb… relied on the owner's access to the value as a reason to include a recipient. It didn't make access a requirement.
   - § 5.1 and § 6.4 require the case to follow these rulings or explain why it departs from them. It does neither on this point.
   - *Cure:* explain from the evidence why control of the recipient is the material question here, as a justified departure under § 6.4, or weigh the links under § 2.4's test of consistency with the pattern.

3. **The verdict rests on G5, an absence of evidence, and G5 as framed doesn't set this Safe apart (Weaknesses, Gaps, step 7; § 3.8, § 5.1, § 6.4).**
   - The case says: "I rest the verdict on that gap." § 3.8 says that absence of evidence "is not determinative alone".
   - The first part of G5 is who holds the owner's key and who the persons behind the accounts are. That is unknown for every Safe.
   - A Safe's own history is likewise made of the acts of its owners' keys. In 0x8b83aa12…, 0x3d837c9e… and 0x586a2ed7…, links in that history placed recipients in the set without knowing who held the keys.
   - In 0x3d837c9e…, the link was itself a transaction "that the Safe's sole owner sent to the recipient".
   - The case distinguishes 0x3d837c9e… only because "the recipient had itself paid the Safe, a link that the Safe's own history showed". It doesn't explain why the keyholder's identity matters for a link in the owner's address's history but not for one in the Safe's history. On the case's own step 3, both are the acts of the same key.
   - The case also cites 0x3d837c9e…'s holding that absence of evidence is not determinative in support of a verdict that the absence decides. That reverses the holding.
   - *Cure:* explain the distinction under § 6.4, or don't treat the keyholder's unknown identity as decisive.

4. **The second part of G5, the relayer hypothesis, rests on no evidence, and step 5 discounts the evidence against it by answering a different question (Argument step 5; § 3.8, § 5.1).**
   - Step 5 asks whether the owner's address is "a relayer for unrelated parties". It finds that "the evidence points away from it".
   - It then discounts the 13-of-14 count with 0x8b83aa12…, on the ground that the count shows "owned by one small set of accounts, not that one person operates them".
   - That answers whether one person or several run the targets, not whether the parties are unrelated. 0x8b83aa12… held that shared owners don't show a relation between a Safe and its payee. It said nothing about whether a submitter's targets are drawn from unrelated parties.
   - Targets owned by one small set of accounts are, by the case's own description, not unrelated parties. The case doesn't explain how thresholds or modules would make them so.
   - What remains of the hypothesis is the "Limit": Etherscan's index might omit targets. That is a possibility without evidence, which § 3.8 doesn't let decide the case.
   - *Cure:* evidence that supports the hypothesis, or drop it as a decisive point. Facts to ask the `detective` for, which bear on either verdict:
     - The settings of `0xdca6ab95…`, which F28 leaves unread, or the reason `arbot` gives for having none. It is the source of the Safe's first funds (F14, F30 d), and 22 of the owner's executions target it (F26). It bears directly on whether this Safe's funds belong to a party unrelated to the recipient.
     - The signers of the recipient's executions that the owner's address submitted, if `arbot` can read them. Their signatures are in the calldata of those transactions, which is onchain data (§ 2.8). This is the "who signed" part of G5.

5. **The case's own Weaknesses could change the verdict (Weaknesses; § 3.8, § 5.1).**
   - The case says that G5 "could reverse the verdict".
   - It also says that a Council that "treats the controller's acts as the user's pattern, as 0x3d837c9e… treated the payment that the Safe's sole owner sent, could find them enough and rule `secure`". Step 3 treats them so.
   - Applying the case's own premise and the closest precedent therefore leads to the opposite verdict. That is a defect in the argument, not a residual gap.
   - *Cure:* this follows from reasons 1 to 4.

6. **The application of 0x6814ad32… and 0xfdc0b5ed… rests on the same discount (Precedents, step 7; § 5.1, § 6.4).**
   - Both rulings found an even balance because no evidence about the recipient existed:
     - 0x6814ad32… found "no role for the recipient";
     - 0xfdc0b5ed… held that "no prior history, recorded purpose, or standard-user behaviour places the recipient in the expected target set".
   - The case concedes "a difference of fact": many links, several confirmed onchain (F16, F30 a, F30 c).
   - It keeps the result only because "the added links depend on G5". That stands or falls with reasons 1 to 4.
   - § 5.1 applies a ruling only to a "materially similar" case. Whether these links make the case materially distinguishable has to be argued on the evidence, not settled by G5.
   - *Cure:* this follows from reasons 1 to 4.

7. **Minor: F21 is derived from a fact that the case doesn't state (Material evidence; § 5.2, § 3.4).**
   - F21 is "derived from F10, F13, F14, F17, F19", but Material evidence has no F17.
   - This doesn't affect the verdict, since the poisoning factor is neutral.
   - *Cure:* state the fact, or correct the reference.
