# Evidence `arbot` couldn't provide

**Priority:** decoding calls through proxies/facets and tuples, and the arguments
or logs of a simulation trace, decided three "not accepted" outcomes in a row
(2d01, c3f9, ffa3), and a fourth on 2026-11-30 (ca755, LI.FI diamond facet tuple receivers).

Open gaps as of research `main` at `9772f28`. Where available, the notes below include a case and a proposed command for the `add-evidence` skill.

## Decoding tuple and struct arguments; simulation logs and transfer recipients

- **Mattered in:** `0x2d0174daa69d…` (decided the outcome: no case accepted). The
  swap's `beneficiary` and `partnerAndFee` are tuple fields of
  `swapExactAmountInOnCurveV1`; `calls -abi` and `simulate` don't decode tuples, and
  the simulation trace shows no transfer recipients.
- **Also mattered in:** `0xca755c0345b5…` (decided the outcome: no case accepted). `swapAndStartBridgeTokensViaLayerSwap`'s `LayerSwapData.depositoryReceiver`, fee recipients and `bridgeData.receiver` are tuple fields. `calls -abi` uses the diamond's ABI, which has no facet functions, so it would also need to resolve a diamond's facet (from the trace's delegatecall) before decoding.
- **Confirmed again in** `0xf5e0bd57bd69…`. The matched LI.FI diamond ABI did not decode the call or identify the receivers. The snapshot trace attempts were rate-limited, so there was no trace evidence to fill the gap.
- **Confirmed on Arbitrum in** `0x85117b365b56…` **and** `0x920f809b3828…`. The verified diamond ABI did not decode the second call at either snapshot. The archive RPC provided historical state but refused the trace method for the first request.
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

## Time of an arbitrary historical block

- **Mattered in:** several reports needed timestamps for history facts outside a request's snapshot and execution timeline.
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

Research `main` has no `explorer` command. The proposed range applies to the PR9 stack's explorer.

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

## Safe owners and history outside the request's supported layout

- `arbot safe` cannot read owners behind a non-§ 2.1 singleton
  (`unknown-singleton`).
- Execution history remains scoped to the request's Safe. There is no command
  to enumerate another account's executions or signers.
