# Arbitration status

Kept current by every run of [`TASK.md`](TASK.md).

- A new FROZEN request goes into **Open**.
- When its report is finished, it moves to **Docket**.
- When it is resolved onchain, or otherwise leaves FROZEN, it is removed from both tables. Its outcome stays in `notes/state.json`.

All requests are under Charter `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`.

Last updated: 2026-12-04, handover from Claude to the scheduled task. The docket page is `docket/site/index.html`. The last Claude-published copy, https://claude.ai/artifact/2rFWUeyvtE3v1f5ZWvc5SV (version 28), is a frozen snapshot that the task can't update.

## Docket

| Request | Draft | Decided by |
| --- | --- | --- |
| `0xc3f9a39d441fff84a1e296ebc6d3bbe26188af4d760829996e489d078b295b73` | insecure (R-4.3) | The user's reviewer decision; the agents' draft was `secure` under R-4.4, the only disputed rule (`notes/cases/c3f9a39d441f/report-agent-r44.md`). Keep the "reviewer decision" note. |
| `0xca755c0345b5141657774799a27e03030689f9e2783c34e11a064bc9f88d8ac2` | not accepted (R-4.3) | 2 judgments, both thrown out |
| `0x5b550c9844dfccfcd6ad6059f706304c1f95fa54e8c2bc942e36c6c7d4e11f8f` | secure (R-4.3) | Accepted case, first judgment |
| `0xb6a14accebc042fba872c7af043db0b7514fe3088762d0f7501feb58f4ece2b2` | secure (R-4.6) | Accepted case, third judgment |
| `0x9de12d44b816ded0a0d3be9d7893d3aff8a81d96ed45b9b3547ac46fcdd9a283` | secure (R-4.3) | Accepted case, first judgment |
| `0xc79f18ff218f4a12a8144c7ef86e50a964798d27ff17ab114ccbf06c6d10ba2a` | insecure (R-4.3) | Accepted case, third judgment |
| `0x230c371217887198ab4122fad0a70b02b95f52d57a392c2606b5e202622fcb8b` | secure (R-4.3) | Accepted case, second judgment |

## Open

Finish these before taking new work. Their files are in `notes/cases/<short>/`.

| Request | Rule | Where it stands | Next step |
| --- | --- | --- | --- |
| `0xed8f58300cf691ec1a5a21aa4ce3d877553d8cdc55fd90c1fc4355701f023399` | R-4.3 | 2 of 3 judgments used. `judgment-1.md` threw out a `secure` case that assumed the owner is the user's key. `judgment-2.md` threw out an `insecure` case whose own premises point to `secure`. | Prosecutor writes `case-7.md`, then oversight, then the last judgment, then `report.md`, or "not accepted". See below. |
| `0xf5e0bd57bd690beb1f5a42bca39274d61dd7967c96adebbf476f59b81040d6ac` | R-4.3 | Setup only: request, status, unclassified, charter, disputed rules (`DENIED` by Candide and OpenCover, `APPROVED` by BlockSec). No evidence yet. | Detective. See below. |

### 0xed8f…

Safe `0x3e4c3c772c1e1c576b7171b4b8e4093641914874` sends its whole USDC balance, 130396630000, to Safe `0x93f96d0775e3d915228bab5e91f5ef09262847aa`. The Safe's sole owner is `0x1578ed833d986c1188d1a998aa5fecd418bef5da`. The evidence about the recipient:

- it is a 2-of-3 Safe that the owner created in 2022;
- the owner submitted 77 of its `execTransaction` calls;
- the owner co-owns other Safes with all three of the recipient's owners;
- the owner funded two of those owners in 2020.

`case-7.md` must:

- ask § 2.4's question from the sole owner's acts, without assuming who holds the key;
- treat unknown control as not determinative, following rulings `0x8b83aa12…` and `0x3d837c9e…`;
- treat G5 (who signs) as an absence of evidence, not determinative alone (§ 3.8);
- apply `0x6814ad32…` and `0xfdc0b5ed…` on the evidence, not conditionally;
- keep oversight's fixes:
  - the 2020 amounts are Etherscan's only;
  - F28 gives thresholds and modules;
  - no "chose";
  - the abbreviation is `0x290ca4da…4e6a`;
  - precedent descriptions as their corpus files record them;
  - F17 listed in Material evidence if cited.

The evidence summary marks G5 decisive, with human review required.

### 0xf5e0…

Safe `0x39a3c202dd07bd3285e7deed94446cf680576b49`, nonce 2, `safeBlock` 26554635. It delegate-calls MultiSendCallOnly 1.4.1:

1. USDC `approve` to the LI.FI diamond `0x1231deb6f5749ef6ce6943a275a1d3e7486f4eae`;
2. a call to the diamond with selector `0x17917a4e` and 1380 bytes of data.

The status shows it was executed after the freeze, which is status only (§ 3.6). It is near-identical to ca755, which was not accepted because `arbot` can't decode the tuple receiver fields. Apply rule 7 of step 5 in `TASK.md`: if the receiver can't be read, mark the gap decisive and report "not accepted" early.
