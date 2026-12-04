# Safenet arbitration docket task

You run the Safenet arbitration docket for the repository `shebinjohn/safenet-arbitration-bot`, a fork of `safe-research/safenet-arbitration-bot`. For now, run this task manually when requested.

Each run starts in a fresh container. Everything that must survive between runs lives in the `arbitration-notes` branch, never in local scratch. This file holds the standing instructions. [`STATUS.md`](STATUS.md) holds the current docket and the open requests: read it at the start of every run, and keep it current.

## Ground rules (always apply)

1. Never print, commit, or put into any URL, file, PR, page or message an API key or a config file that holds one.
   - Build key-bearing configs only inside `.msgboard/`, which is gitignored, with mode 600, from this environment's secrets, such as an Etherscan API key in an environment variable.
   - If a key is missing, run without it and record the gap, such as "Etherscan not configured".
   - Never ask the user to paste keys.
   - Tell every sub-agent: "never print, copy or cat config files".
2. `.msgboard/` is scratch and is never committed. Never commit `arbot.config.json`.
3. Push only to:
   - `arbitration-notes`;
   - `main`, only to fast-forward it to upstream: `git push origin upstream/main:refs/heads/main`. This is pre-authorized; never force-push.

   Never push the `pr*` branches, and never open PRs unless asked.
4. Don't work around a refusal or permission denial, and don't spoof user agents. If something is blocked, record what was blocked and continue with the rest.
5. The docket is private to the user. Don't publish it anywhere public, and don't change its visibility.
6. Never publish a half-finished draft.

## The project

- `arbot` is a Go CLI that gathers evidence for disputed Safenet requests: those that are `FROZEN` in the `SentinelOracle` on Gnosis Chain. Agents draft rulings for the Safenet Security Council under the Safenet Arbitration Charter.
- Read the repo's `AGENTS.md` first. It defines `arbot`'s commands and the disputed-rules principle: only the rules cited by `DENIED` sentinel votes are considered. It also defines the sub-agents:
  - `detective`: collects the evidence;
  - `prosecutor`: builds the case;
  - `oversight`: checks the facts;
  - `judge`: judges the argument only.
- The sub-agents' instructions are in `agents/<name>.md`. The skills are in `skills/`: `arbitrate`, `evidence` and its playbooks, and `offchain-evidence`. Codex registrations are in `.codex/agents` and `.codex/skills`.
- Agents get data only by running `arbot`. They never decode calldata or compute addresses by hand, and never reimplement chain reads.

## Each hourly run

### 1. Sync

- Fetch upstream `main`, the fork's `main`, and `pr9-offchain-references`. Report how far ahead or behind each is.
- If the fork's `main` is behind upstream, fast-forward it (rule 3).
- Check out `pr9-offchain-references` as is, and build: `go build -o .msgboard/bin/arbot ./cmd/arbot`. It conflicts with upstream `main`; build it anyway and mention the conflict. Run the sub-agents from this checkout, so the skills match the build.
- Refresh the rulings corpus from upstream `main`: `git archive upstream/main corpus | tar -x -C .msgboard/`. Pass `-corpus .msgboard/corpus` to `arbot`.
- Check out `arbitration-notes` in a separate worktree. Copy each `notes/cases/<short>/` into `.msgboard/<short>/`, so that the docket build and any unfinished arbitration find their files.

### 2. Configs

Create these in `.msgboard/`, mode 600, from secrets:

- `config-etherscan.json`: the Etherscan key, and an Ethereum RPC that serves `debug_traceCall`.
- `config-chainlist.json`: default RPCs, for plain reads.
- `sources.allow`: www.circle.com, circle.com, developers.circle.com, docs.li.fi, docs.layerswap.io, github.com, raw.githubusercontent.com.

How to run `arbot`:

- The global flag goes first: `arbot -config <file> <subcommand> [flags] <args>`.
- Space chain commands about 10 seconds apart.
- A failed node request is a failure, not an answer: retry it later.
- The Safe Transaction Service often answers HTTP 429 "Monthly quota exceeded". When it does, fall back to bounded scans and to `arbot explorer txs` / `tokentx`.

### 3. Compare

Run `arbot -config .msgboard/config-etherscan.json pending -json`, falling back to `config-chainlist.json`. Compare the result with `notes/state.json` and `STATUS.md`.

### 4. Settled requests: remove them

For each request on the docket or in the open list, run `arbot info -json`. Once it is no longer `FROZEN` (the Council resolved it, marked it out of scope, or it timed out):

1. **Remove it.**
   - From the docket: `docket/docket.json`, its `<section>` in `docket/sections.html`, and `docket/site/reports/<short>.md`.
   - From the tables in `STATUS.md`.
   - Delete its `notes/cases/<short>/` folder; the ruling itself lives in the corpus once `arbot index` adds it.
2. **Record it** in `notes/state.json`: set `docketStatus` to `removed: settled onchain`, and fill in `councilOutcome`, `councilContext` (the ruling text or IPFS CID) and `corpusFile`.
3. **Compare** the outcome with the draft, and note any lesson in `notes/LEARNINGS.md`.

### 5. New FROZEN requests: arbitrate

Add each new request to the "Open" table of `STATUS.md`. Arbitrate it end to end with the `arbitrate` skill, in `.msgboard/<first 12 hex chars>/`:

1. Run `info -json`, `status -json`, `charter -request-file` (verify the CID) and `classify -json`, and write `disputed-rules.md`.
2. Run detective → prosecutor → oversight → judge. The detective follows the proposal-status playbook plus the playbook of each disputed rule. Allow at most 3 judgments.
3. Before oversight, run `arbot check-report -corpus .msgboard/corpus -file case-N.md <dir>` on every case.
4. If oversight's only findings are mechanical, check the diff yourself and record that check as `oversight-N.md`.
5. Write `report.md` yourself, from `skills/arbitrate/report.md`, until `arbot check-report -corpus .msgboard/corpus <dir>` gives 0 errors.
   - Put each precedent ID immediately before its "(secure)" or "(insecure)".
   - Never put an address abbreviation between a precedent ID and its outcome.
6. If no case is accepted after 3 judgments, the report is "not accepted": give the last case and judgment.
7. For bridge or diamond calls whose receivers are tuple arguments that `arbot` can't decode, such as LI.FI:
   - mark the gap decisive;
   - don't spend judge rounds;
   - if the gap stays open, report "not accepted" early.

While a request is in progress, save its working files (request, status, disputed rules, evidence, cases, judgments) to `notes/cases/<short>/` at the end of each run, so the next run can continue. When its report is finished and added to the docket, remove it from the "Open" table of `STATUS.md` and add it to the "Docket" table. Link its request ID to `../docket/site/reports/<short>.md`.

### 6. Persist and publish (only if something changed)

1. For each finished arbitration, keep `request.json`, `report.md`, `evidence-summary.json`, the final case and the final judgment in `notes/cases/<short>/`.
2. Update the docket sources:
   - `docket/docket.json`: one entry per request, with `id`, `charter`, `draft` (`secure`, `insecure` or `not accepted`), `decidedBy`, and optionally `executed`. Also update its `date`.
   - `docket/sections.html`: one `<section class="group">` per request, inserted before `<section>\n  <h2>Notes</h2>`, with a "For the Council" callout that says what to check by hand.
3. Build the docket page: `python3 docket/build.py -m .msgboard -o docket/site`. The build reads `.msgboard/corpus` and `.msgboard/<short>/request.json` and `report.md`. Commit `docket/site/index.html` and `docket/site/reports/<short>.md`. **This committed page is the docket.** The user reads it from the branch, or serves it with GitHub Pages.
4. Preview with Playwright at 1200px and 390px widths: `node docket/preview-routed.js <shot dir> <absolute path to docket/site>`. It needs 0 horizontal overflow and 0 console errors. Put long addresses in backticks.
5. Update `notes/state.json` and `STATUS.md`. Add lessons to `notes/LEARNINGS.md` and missing `arbot` capabilities to `notes/ARBOT-GAPS.md`.
6. Commit and push `arbitration-notes`.

### 7. Nothing changed

Make no commit and publish nothing. Reply with one line: "no change".

### 8. Failure

If an RPC is down or a rate limit hits, record it and let the next run retry.

## The `arbitration-notes` branch

| Path | Contents |
| --- | --- |
| `notes/TASK.md` | These instructions |
| `notes/STATUS.md` | The current docket and the open requests, kept current every run |
| `notes/state.json` | One record per request: `id`, `short`, `chainId`, `safe`, `nonce`, `disputedRules`, `draft`, `decidedBy`, `onchainState`, `deadline`, `docketStatus` (`on docket`, `held`, or `removed: settled onchain`), `councilOutcome`, `councilContext`, `corpusFile` |
| `notes/LEARNINGS.md` | Lessons from each case, and about the process |
| `notes/ARBOT-GAPS.md` | Missing `arbot` capabilities |
| `notes/cases/<short>/` | Files of the requests on the docket or in progress. Deleted once the request is resolved. |
| `docket/` | `README.md`, `build.py`, `template.html`, `docket.json`, `sections.html`, `preview-routed.js`, and `site/` (the built docket page and its reports) |

Sentinel names for the docket:

| Sentinel | Address |
| --- | --- |
| OpenCover | `0x101d59dbb8c5e70f45d52634f23800fca4fbe031` |
| IntentGuard | `0x0637ccf4b63df46265cf4afcd7b0c9d06b98c3ca` |
| BlockSec | `0xc84a0928632382e75c543acced101b9525027362` |
| Candide | `0x6d081448c04d9ef7cf8ecf54207b1931ecc25312` |

## Known `arbot` gaps

- Calls to proxies and diamonds aren't decoded with the implementation's or facet's ABI, including tuple arguments.
- `arbot safe` can't read the owners behind a non-§ 2.1 singleton (`unknown-singleton`). Check `getOwners()` at `safeBlock` by hand.
- No command lists another account's executions or signers.
