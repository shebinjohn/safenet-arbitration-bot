# Evidence for `0xec3d3f69b9500ae7783f1169d3df484e400a8c13516b74fdbbf461f8fd889852`

## Request

State `FROZEN`. Safe `0x10bf82acdf6e39eafb8a1248fca54dfae4068466` on Ethereum Mainnet, chain 1. Proposal at 2026-12-10T21:20:35Z, Gnosis Chain block 49722876. Both `safeBlock` and `ethereumBlock` are 26602452, at 2026-12-10T21:20:23Z. Charter CID `bafkreigg6ajqdb52kb644wcxegurt7r6jlclru4mjy3lwxkbh6avm3vgre`. The only disputed rule is R-4.3. Playbooks: proposal-status and value-recipient.

## Proposal status

Saved `arbot status` reports `FROZEN`. Safe nonce was 0 at the snapshot and 1 at the queried latest block. The proposed call executed `after-freeze` in transaction `0x7ade11933fad0cbb44a3b4c1a2180f6b2901238986e52abe02b6b49e809430f1`, Ethereum block 26602575 at 2026-12-10T21:44:59Z. The Safe Transaction Service (https://api.safe.global/tx-service/eth, observed 2026-12-11T09:14:31Z) located the transaction, and arbot confirmed the Safe's ExecutionSuccess log in the receipt. This later execution is status only under § 3.6.

## Transaction

The proposal has Safe nonce 0 and one root `CALL` to `0xe6bfd33f52d82ccb5b37e16d3dd81f9ffdabb195`, with zero native value. `arbot calls` decoded `transfer(address,uint256)` for `0x738e8e6a0212d9f9f207f37a46c89e6abaa149d3` and 1000000000000000000 base units. The refund fields `safeTxGas`, `baseGas` and `gasPrice` are zero, and both refund addresses are `0x0000000000000000000000000000000000000000` in the request.

## Leads

- Sentinel `0xc84a0928632382e75c543acced101b9525027362`: `DENIED`, `R-4.3`. Cited rules: R-4.3.
- Sentinel `0x6d081448c04d9ef7cf8ecf54207b1931ecc25312`: `APPROVED`, empty reason. Cited rules: none.

The votes define scope under § 2.14.

## Evidence

- **F1** (R-4.3, § 2.4). arbot decoded a root CALL to `0xe6bfd33f52d82ccb5b37e16d3dd81f9ffdabb195` as `transfer(address,uint256)` with recipient `0x738e8e6a0212d9f9f207f37a46c89e6abaa149d3` and amount 1000000000000000000 base units. The call carries zero native value. The decoded arguments describe the proposal.
  Source: onchain: arbot calls -json -request-file request.json. As of: chain 1, block 26602452, 2026-12-10T21:20:23Z.
- **F2** (R-4.3, § 2.4). The token contract `0xe6bfd33f52d82ccb5b37e16d3dd81f9ffdabb195` emitted a Transfer log from `0x738e8e6a0212d9f9f207f37a46c89e6abaa149d3` to the Safe `0x10bf82acdf6e39eafb8a1248fca54dfae4068466` for 1000000000000000000 base units in transaction `0xf75807c56483cddd31db67f995b6e524bea14f979bd4455a7622084c9d192f97`, block 26602445, log index 14.
  Source: onchain: arbot events -json -request-file request.json 0xf75807c56483cddd31db67f995b6e524bea14f979bd4455a7622084c9d192f97 independently confirms the chain log located by the transfer query. As of: chain 1, block 26602445, 2026-12-10T21:18:59Z.
- **F3** (R-4.3, § 2.4). The Safe Transaction Service supplied one indexed block for the inbound transfer query (listed 1, blocks 1, unmatched 0). The query coverage depends on the index.
  Source: offchain: arbot transfers -in -all -json -request-file request.json, https://api.safe.global/tx-service/eth, observed 2026-12-11T09:13:15Z. Used to locate candidate blocks. The transfer attributes in F2 come from the chain log.. As of: chain 1, block 26602452, 2026-12-10T21:20:23Z.
- **F4** (R-4.3, § 2.4). The proposal's `oracleData` is `0x`, so the request has no protocol-recorded purpose.
  Source: onchain: request.json: proposal.oracleData. As of: chain 100, block 49722876, 2026-12-10T21:20:35Z.
- **F5** (R-4.3, § 2.4). The proposed token contract, base-unit amount and payee match the token contract, amount and sender in F2. The logged transfer runs in the opposite direction and predates the proposal snapshot.
  Source: derived from F1, F2. As of: chain 1, block 26602452, 2026-12-10T21:20:23Z.
- **F6** (R-4.3, § 2.4). At the proposal snapshot, arbot identifies both the Safe proxy and its singleton as version 1.5.0.
  Source: onchain: arbot calls -json -request-file request.json. As of: chain 1, block 26602452, 2026-12-10T21:20:23Z.

## Gaps

- **G1** (R-4.3, § 2.4). Token metadata, economic value and assurance about the token's behavior. The decoded proposal and observed log establish the contract and base-unit values. The current record does not independently establish token identity, economics, or actual effects of the proposed transfer. Non-decisive on the evidence collected.
- **G2** (R-4.3, § 2.4). Recipient control, creation, full history, and public labels. The historical link establishes an address-level relationship through a log. It does not show who controls the recipient, all other dealings, or labels and flags. Non-decisive on the evidence collected.
- **G3** (R-4.3, § 2.4). Complete history of the Safe with the recipient and standard user behavior. Only the indexed inbound query is available here. It cannot establish unindexed transfers, module activity, native outbound transfers, ERC-721 history, or native deposits before the Safe had code. No standard-user comparison was made. Non-decisive on the evidence collected.

## Conflicts

None identified.

## Excluded

No evidence from execution of the proposed call is used.
