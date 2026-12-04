# Arbitration status

Kept current by every run of [`TASK.md`](TASK.md).

- A new FROZEN request goes into **Open**.
- When its report is finished, it moves to **Docket**.
- When it is resolved onchain, or otherwise leaves FROZEN, it is removed from both tables. Its outcome stays in `notes/state.json`.

All requests are under Charter `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`.

Last updated: 2026-12-04. The docket page is [docket/site/index.html](../docket/site/index.html).

## Docket

| Request | Draft | Decided by |
| --- | --- | --- |
| [`0xc3f9a39d441fff84a1e296ebc6d3bbe26188af4d760829996e489d078b295b73`](../docket/site/reports/c3f9a39d441f.md) | insecure (R-4.3) | The user's reviewer decision; the agents' draft was `secure` under R-4.4, the only disputed rule (`notes/cases/c3f9a39d441f/report-agent-r44.md`). Keep the "reviewer decision" note. |
| [`0xb6a14accebc042fba872c7af043db0b7514fe3088762d0f7501feb58f4ece2b2`](../docket/site/reports/b6a14accebc0.md) | secure (R-4.6) | Accepted case, third judgment |
| [`0x230c371217887198ab4122fad0a70b02b95f52d57a392c2606b5e202622fcb8b`](../docket/site/reports/230c37121788.md) | secure (R-4.3) | Accepted case, second judgment |
| [`0xed8f58300cf691ec1a5a21aa4ce3d877553d8cdc55fd90c1fc4355701f023399`](../docket/site/reports/ed8f58300cf6.md) | secure (R-4.3) | Accepted case, third judgment; human review required |
| [`0xf5e0bd57bd690beb1f5a42bca39274d61dd7967c96adebbf476f59b81040d6ac`](../docket/site/reports/f5e0bd57bd69.md) | not accepted (R-4.3) | Stopped before judgment; bridge receivers undecoded |

## Open

No cases are awaiting a draft.

| Request | Rule | Where it stands | Next step |
| --- | --- | --- | --- |
