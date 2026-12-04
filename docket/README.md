# Docket generator

Builds the "Safenet Arbitration Docket" artifact page.

- `docket.json`: the requests on the docket (newest last), their draft verdict
  (`secure`, `insecure`, `not accepted`), how they were decided, and when the Safe
  executed the transaction (status only). Also the sentinel names, from
  <https://docs.safefoundation.org/safenet-aegis/governance/participant-selection#current-participant-set>.
- `sections.html`: the fact-pattern sections, Council callouts and Notes, with link
  macros (`{{req:…}}`, `{{addr:<chain>:<address>[|text]}}`,
  `{{tx:<chain>:<hash>[|text]}}`, `{{prec:0x<prefix>}}`, `{{sentinel:<address>}}`).
  Precedents resolve to the `record:` of their corpus header.
- `template.html`: the page, with `{{…}}` placeholders.

Inputs from `.msgboard/`: `<short-id>/request.json` (`arbot info -json`),
`<short-id>/report.md`, and `corpus/` (from `git archive upstream/main corpus`).

```bash
python3 docket/build.py -o .msgboard/docket-out
(cd .msgboard/docket-out && python3 -m http.server 8765) &
node docket/preview.js /path/to/screenshots   # 1200px and 390px: overflow, console errors, every report opens
```

Publish `.msgboard/docket-out/index.html` with `reports/<short-id>.md` as files to
the existing artifact URL (it keeps its `downloads` capability and sharing). To
remove a settled request, delete it from `docket.json` and its section from
`sections.html`, and pass `null` for its report path on publish.

## Reconcile with live chain state

Run this from the `arbitration-notes` checkout. Build `arbot` from the current
research `main` checkout and refresh the upstream corpus before each run.
Use a local, ignored RPC configuration that has a working Gnosis endpoint.
Keep any credentials in mode-600 configuration in `.msgboard/`.

```bash
mkdir -p .msgboard
git fetch https://github.com/safe-research/safenet-arbitration-bot.git main
git archive FETCH_HEAD corpus | tar -x -C .msgboard/
flock .msgboard/reconcile.lock python3 docket/reconcile.py \
  --arbot /absolute/path/to/arbot --config .msgboard/hourly-rpcs.json \
  --corpus .msgboard/corpus --apply
```

Omit `--apply` to report changes without writing files. A healthy no-change run
prints `no change`. A request missing from `pending` is removed only after
`info` confirms a terminal state. New frozen requests enter the Open table
with their chain data so the arbitration workflow can prepare a draft.
Run `docket/preview-routed.js` against the rebuilt `docket/site` before
committing. Publish changes only to `arbitration-notes`.
