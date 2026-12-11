# Oversight 1 for `case-1.md`

## Result

**Problems found.** One mechanical provenance correction is required. `arbot check-report` returned 0 errors and 0 warnings. The address, token, amount, cutoff and precedent match the saved sources.

## Evidence

- F3 describes a recipient-filtered call and gives a command with `-from`. The saved `transfers-in.json` is from the unfiltered indexed inbound query, as confirmed by the orchestrator who ran the command. That query listed one candidate in one block, with zero unmatched. The observed transfer was then matched to the decoded payee. Update F3 and its command in the evidence record and summaries. In G3, use “indexed inbound query” in place of “filtered indexed query.” The scope limitation remains because the query depends on the index.
- The saved call decodes `transfer(address,uint256)` to `0x738e8e6a0212d9f9f207f37a46c89e6abaa149d3` for 1000000000000000000 base units of token `0xe6bfd33f52d82ccb5b37e16d3dd81f9ffdabb195`. The saved indexed result and separate receipt agree on a Transfer log at index 14 from that address to the requesting Safe `0x10bf82acdf6e39eafb8a1248fca54dfae4068466`, for exactly that amount and token. The receipt's block 26602445 predates the request's Ethereum cutoff 26602452. No live reads were rerun.

## Case

- Replace “recipient-filtered query” in F3 and “recipient-filtered” in G3 with “indexed inbound query” and “indexed inbound,” respectively. The correction changes neither the recorded transfer nor the matching fields.
- The denied vote cites R-4.3, the Charter quotations match the CID-verified text, and the case treats the later execution as status only. The cited secure ruling for `0x3296fc227b790dcc866b4d5060408027c725e6a8c60bc8f262e87c35d75586cd` describes the same payee, token and amount for a different requesting Safe. The case preserves the distinction and makes no claim of fully indexed history. No other case findings.
