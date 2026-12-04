# Oversight 7 for `case-7.md`

## Result

**Problems found.** One source-scope correction affects how the case describes the absence of a direct historical link. The affirmative links in F16 and F30 are supported by the saved evidence. The local `arbot check-report` returned 0 errors and 0 warnings.

## Evidence

- **F11 and F13 overstate the coverage of the historical reads.** F9 records all Safe nonces through the snapshot, and F10 lists the root call targets. Some historical call arguments are undecoded. F13 records zero outgoing transfers listed by the Safe Transaction Service and zero indexed blocks to check. That result cannot establish that no token transfer log exists anywhere. F14 likewise describes the inbound transfers in the listed blocks. State that the recipient is absent from the recorded root targets, decoded arguments and indexed transfers. Leave internal calls, undecoded arguments and unindexed transfers open, as G4 already does. Apply the same narrowing in the machine-readable and Markdown evidence summaries where these facts are repeated.
- Checked the cited values against the saved request, pre-proposal evidence and summaries. The recorded same-token payment, successful call to the recipient and submission of the first funding execution correspond to F30(a), F30(c) and F30(d), respectively. The case identifies F18 and the wider Etherscan counts as indexer observations. It correctly limits the onchain check of the earlier funding transactions to sender, target, success and block. G5 remains open and decisive in the saved summary, with human review required. This pass did not rerun live RPC reads.

## Case

- In steps 1 and 6, material evidence F9–F15 and Weaknesses, qualify statements that no previous execution involved the recipient or that the Safe never paid it. The coverage supports no direct link found in the recorded root targets, decoded arguments or indexed transfers. This is a scope correction. It adds no contrary evidence and does not change the three affirmative links above.
- The disputed rule and the vote that cites it agree with the request. All five cited corpus rulings exist. Their stated outcomes, the treatment of unknown control and owner overlap, and the distinction between a proxy’s type and evidence about a specific payee agree with the cited rulings. No other case findings.
