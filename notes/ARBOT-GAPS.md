# Evidence `arbot` couldn't provide

**Priority:** decoding calls through proxies/facets and tuples, and the arguments
or logs of a simulation trace, decided three "not accepted" outcomes in a row
(2d01, c3f9, ffa3), and a fourth on 2026-11-30 (ca755, LI.FI diamond facet tuple receivers).

Each gap lists where it mattered and a proposed command for the `add-evidence` skill.

## Decoding tuple and struct arguments; simulation logs and transfer recipients

- **Mattered in:** `0x2d0174daa69d…` (decided the outcome: no case accepted). The
  swap's `beneficiary` and `partnerAndFee` are tuple fields of
  `swapExactAmountInOnCurveV1`; `calls -abi` and `simulate` don't decode tuples, and
  the simulation trace shows no transfer recipients.
- **Also mattered in:** `0xca755c0345b5…` (decided the outcome: no case accepted). `swapAndStartBridgeTokensViaLayerSwap`'s `LayerSwapData.depositoryReceiver`, fee recipients and `bridgeData.receiver` are tuple fields. `calls -abi` uses the diamond's ABI, which has no facet functions, so it would also need to resolve a diamond's facet (from the trace's delegatecall) before decoding.
- **Proposed:** decode tuple/struct arguments from a verified ABI in `arbot calls
  -abi` and `arbot simulate`, and have `arbot simulate -json` list the logs the
  simulated call emits, with ERC-20 `Transfer` events decoded (token, from, to,
  value).

## View calls and storage reads on any contract

- **Mattered in:** d39d, f8a4, b2aa (vault `pendingSilo`, roles, claimable
  amounts, `whitelistManager`); 2d01 (router owner, facets); c3f9 (`localTokenMessenger()`, `isMinter`, `masterMinter()`; the reopened case had to derive them from a simulation); ca755 (`LAYERSWAP_DEPOSITORY()`, `isWhitelisted(address)`).
- **Proposed:** `arbot view -request-file <path> [-block N] <address> <signature>
  [args...]` (eth_call of a view function at `safeBlock`, decoded by the signature),
  and `arbot storage -request-file <path> [-block N] <address> <slot>`.

## Time of a past block

- **Mattered in:** several reports needed timestamps for history facts.
- **Proposed:** `arbot block -request-file <path> [-chain safe|ethereum|gnosis]
  <number>` printing the block's number, hash and time.

## Public security flags or labels (§ 2.7)

- **Mattered in:** `0x3296fc227b79…` (decisive and open; drives "human review"),
  `0x863d07a43e2c…` (flags on recipient unchecked).
- **Proposed:** `arbot labels -request-file <path> <address>`, reading a trusted,
  free public label/flag source with URL and observation time. No suitable provider
  identified yet.

## Decoding a proxy call with its implementation's ABI

- **Mattered in:** `0xffa3c8072266…` (G1/G2: Pendle RouterV4 facet
  `exitPostExpToToken` `receiver` undecoded; decided the outcome), `0xc3f9a39d441f…` (G1/G3: `depositForBurn` arguments on a
  CCTP `TokenMessengerV2` proxy; `calls -abi` uses only the proxy's own ABI).
- **Proposed:** `arbot calls -abi` and `arbot simulate -trace` follow a proxy to the
  implementation (EIP-1967 slot or trace delegatecall) and decode with its verified
  ABI; or an `-abi-from <address>` flag.

## Reading proxy storage slots (EIP-1967 implementation/admin)

- **Mattered in:** `0xa7682c035962…` (G10/G14: the vault's stored `pendingSilo`
  and the proxy's implementation history; weighed as minor ambiguity), `0xc3f9a39d441f…` (G2; the judge named the spender's admin as the
  onchain link that could settle § 2.4).
- **Proposed:** `arbot storage -request-file <path> <address> <slot>` with named
  slots `eip1967.implementation` / `eip1967.admin`, plus `arbot view` for `owner()`.

## `arbot explorer` block ranges

- **Mattered in:** `0xc3f9a39d441f…` (G4/G10: Etherscan listings capped at 10000,
  no `-from-block`/`-to-block`, so a pre-`safeBlock` usage window can't be isolated).
- **Proposed:** `-from-block`/`-to-block` on `arbot explorer txs` and `tokentx`.

## Listing an address's logs over a block range

- **Mattered in:** `0xa7682c035962…` (G14: `Upgraded` events of a vault proxy between
  creation and safeBlock; also decoding the `Upgraded(address)` topic, which the
  detective read from memory).
- **Proposed:** `arbot logs -request-file <path> -address <a> [-topic0 <sig>]
  [-from-block N] [-to-block N]`, with well-known proxy events (`Upgraded`,
  `AdminChanged`) added to `internal/events`.

## Upstream main review, 2026-12-04 (`9772f28`)

| Gap | Status on research `main` |
| --- | --- |
| ABI tuples, proxy/diamond implementations and facets | Open. The ABI library handles tuple types, but the `calls` CLI exposes built-in decoders and has no `-abi`. The trace can identify a delegatecall target, but it does not resolve the facet ABI or decode tuple fields. |
| Simulation call arguments, emitted logs and transfer recipients | Partial. `simulate -trace` exposes nested frames with addresses, selectors and input sizes. It does not expose decoded frame arguments or emitted ERC-20 transfer logs. `events` parses receipts of mined transactions, not simulation output. |
| Arbitrary view calls and storage, including EIP-1967 slots | Open. `safe -address/-block` reads known Safe layouts, and `account` reads account metadata. There is no general `view` or `storage` command. |
| Historical timestamps and execution timing | Partial. PR #44 puts the Ethereum and Safe snapshot timestamps in `info`; PRs #45–#47 expose execution timing and identify executions before the proposal as onchain evidence. There is no CLI to look up an arbitrary historical block. |
| Public security flags or labels | Open. No `labels` command or corresponding trusted public provider. |
| Explorer block ranges | Open. Research `main` has no `explorer` command. The PR9 stack's explorer does not expose a two-ended block range. |
| Arbitrary address logs over a range | Open. `events` requires a transaction hash, and the bounded scans in `executions` and `transfers` are purpose-specific. |
| Unknown Safe singleton owners, other accounts' executions/signers | Open. `safe` still requires a supported singleton. The execution history command is scoped to the Safe of the request. |

Research `main` can reconcile the live docket through `pending` and `info`. The PR9 stack still supplies the off-chain `source`, `explorer`, and `check-report` commands for evidence collection and report validation.
