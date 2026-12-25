# Which blockchains are best for stablecoin payments between banks?

For stablecoin payments between banks, the right blockchain depends on the settlement asset, who issues it and whether banks need a shared token or separate ledgers. Examples as of 19 December 2026 are [Qivalis's EURqi e-money token, in rollout on Ethereum](https://qivalis.eu/press/news/qivalis-begins-phased-rollout-of-its-euro-denominated-e-money-token), [JPMorgan's bank deposit token, announced for Base and Ethereum](https://www.jpmorgan.com/payments/newsroom/jpm-coin-live-on-ethereum), [Swift's ledger, which coordinates obligations between banks' own ledgers](https://www.about.hsbc.com.hk/news-and-media/hsbc-and-standard-chartered-execute-first-live-tokenised-deposit-transaction-on-swifts-blockchain) and [Rayls, which documents private EVM chains for institutions and a public chain for liquidity](https://www.rayls.com/what-is-rayls).

In my read-only Rayls mainnet study, the 40 USDC.e escrow transfers selected from the explorer for 24 Oct to 18 Dec 2026 each matched a USDr mint or burn of the same amount in the same transaction. The [raw transaction logs](data/explorer_transaction_logs), [per-transaction results](data/usdr_event_matches.json) and [verification summary](data/usdr_event_summary.json) are included.

*Author: Anazoro · Research 22 Oct – 19 Dec 2026 · Updated 22 December 2026 · Read-only research; block numbers and hashes recorded for December snapshots (see [Evidence](#4-what-i-checked-myself)) I wrote this for The Rail, the Rayls community program, where members earn points for their work· This is research, not legal or financial advice.*

---

## Contents

1. [Key findings](#1-key-findings)
2. [Definitions used here](#2-definitions-used-here)
3. [Who uses what](#3-who-uses-what)
4. [What I checked myself](#4-what-i-checked-myself)
5. [Where Rayls fits](#5-where-rayls-fits)
6. [What this covers and what it does not](#6-what-this-covers-and-what-it-does-not)
7. [How to reproduce](#7-how-to-reproduce)
8. [Sources](#8-sources)

Evidence labels: `RPC` = I read it from a node at a recorded block. `EXPLORER` = read from a block explorer or its API. `ISSUER` = the institution's own publication. `INFERRED` = my reading, not stated by any source.

---

## 1. Key findings

1. Three different settlement models. Issuer announcements cover bank deposit tokens ([JPMorgan](https://www.jpmorgan.com/payments/newsroom/jpm-coin-live-on-ethereum)), a consortium-issued token in a controlled rollout ([Qivalis](https://qivalis.eu/press/news/qivalis-begins-phased-rollout-of-its-euro-denominated-e-money-token)) and a shared coordination ledger ([Swift](https://www.swift.com/about-us/media-centre/press-releases/swifts-blockchain-ledger-ready-use-17-banks-set-pioneer-tokenised-cross-border-payments-trusted-global-infrastructure)). They are not direct substitutes. `ISSUER`
2. Swift coordinated the first reported live interbank transaction. HSBC says the obligations from that transaction were recorded on HSBC's and Standard Chartered's own systems, and Swift's ledger matched and netted them before settlement through existing systems ([HSBC](https://www.about.hsbc.com.hk/news-and-media/hsbc-and-standard-chartered-execute-first-live-tokenised-deposit-transaction-on-swifts-blockchain)). `ISSUER`
3. "Live" and "tokens outstanding" are different facts. JPMorgan announced JPM Coin on Ethereum on 19 Oct 2026. At my pinned reads on 18 Dec 2026, the Ethereum contract had zero supply and was paused, while the Base contract had 1,001,000.00 JPMD outstanding and was not paused. `RPC`
4. A bank-consortium stablecoin exists on Ethereum, in a first phase. Qivalis says activity on the EURqi contract is limited to issuance and redemption between Qivalis and onboarded partners ([Qivalis](https://qivalis.eu/press/news/qivalis-begins-phased-rollout-of-its-euro-denominated-e-money-token)). At Ethereum block 26659527 the contract showed a total supply of 6,027.90 EURqi. `ISSUER` + `RPC`
5. On Rayls, USDr supply and its escrow moved one-to-one. Between my unpinned October reading and the pinned 18 Dec reading, USDr supply and the escrow's USDC.e balance each fell by exactly 1,134.066274. All 30 incoming USDC.e transfers had an equal USDr mint, and all 10 outgoing transfers had an equal USDr burn, in the same transaction. `EXPLORER`; one outflow also confirmed by an RPC receipt (`RPC`).

---

## 2. Definitions used here

- Tokenized deposit (deposit token): a token that represents a claim on a deposit at the issuing bank. JPMorgan calls JPM Coin a [USD-denominated deposit token](https://www.jpmorgan.com/payments/newsroom/jpm-coin-live-on-ethereum).
- Stablecoin / e-money token: here, a euro-denominated token issued against reserves: Qivalis's EURqi, which [Qivalis describes](https://qivalis.eu/press/news/qivalis-begins-phased-rollout-of-its-euro-denominated-e-money-token) as a euro-denominated e-money token under MiCA.
- Coordination ledger: a shared ledger that matches and nets obligations between banks without holding the deposits itself (Swift's design, above).
- Gas token: the token used to pay transaction fees. On the Rayls Public Chain it is USDr ([Rayls docs](https://docs.rayls.com/docs/public-chain-tokenomics)).

---

## 3. Who uses what

Status reviewed through 19 December 2026.

| Model | Example | Where it runs | Status and dated observations | Evidence |
|---|---|---|---|---|
| Bank deposit token | JPMorgan JPM Coin (JPMD) | Base and Ethereum, restricted token | Announced on Base (Nov 2025) and Ethereum (19 Oct 2026) for institutional clients ([JPMorgan](https://www.jpmorgan.com/payments/newsroom/jpm-coin-live-on-ethereum)); Ethereum paused with zero supply at my 18 Dec snapshot | `ISSUER` + `RPC` (section 4.3) |
| Bank deposit token | Citi Token Services | Private-permissioned blockchain | Live in seven markets ([Citi](https://www.citigroup.com/global/news/press-release/2026/citi-token-services-expands-global-footprint-japan-united-arab-emirates)) | `ISSUER` only |
| Bank-consortium stablecoin | Qivalis EURqi | Ethereum | Phased rollout from 8 Dec 2026; issuance and redemption between Qivalis and onboarded partners; owned by 37 banks across 15 countries ([Qivalis](https://qivalis.eu/press/news/qivalis-begins-phased-rollout-of-its-euro-denominated-e-money-token)) | `ISSUER` + `RPC` (section 4.2) |
| Coordination ledger | Swift blockchain-based ledger | Swift's ledger, between banks' own systems | Ready for initial use 9 Jul 2026 with 17 banks preparing pilots ([Swift](https://www.swift.com/about-us/media-centre/press-releases/swifts-blockchain-ledger-ready-use-17-banks-set-pioneer-tokenised-cross-border-payments-trusted-global-infrastructure)); first live interbank transaction by HSBC and Standard Chartered announced Aug 2026 ([HSBC](https://www.about.hsbc.com.hk/news-and-media/hsbc-and-standard-chartered-execute-first-live-tokenised-deposit-transaction-on-swifts-blockchain), [Standard Chartered](https://www.sc.com/EN/press-release/standard-chartered-and-hsbc-execute-first-live-tokenised-deposit-transaction-on-swifts-blockchain-based-ledger)) | `ISSUER` only |
| Stablecoin settlement pilot (card network) | Visa | Nine blockchains: Arc, Avalanche, Base, Canton, Ethereum, Polygon, Solana, Stellar, Tempo | $7 billion annualized run rate on 29 Apr 2026 ([Visa](https://corporate.visa.com/en/sites/visa-perspectives/newsroom/visa-expands-stablecoin-settlement-adds-five-blockchains.html)) | `ISSUER` only |
| Private ledger per institution + public chain | Rayls (Sovereign, Private Network, Public Chain) | Institution-run EVM ledgers; public EVM Layer 1 with USDr gas | Public Chain documented with USDr as gas token ([Rayls docs](https://docs.rayls.com/docs/public-chain-tokenomics)) | `ISSUER` + `RPC` + `EXPLORER` (section 4.1) |



![Institutional stablecoin and deposit-token payment models comparing infrastructure, access, compliance and evidence status](assets/institutional-payment-models.svg)


### How to read the table

- The models are not substitutes. Swift coordinates obligations, JPMD is a commercial-bank deposit liability, and EURqi is a shared e-money token.
- Visa's pilot is card-network settlement. Visa describes issuers and acquirers settling with Visa across several chains ([Visa](https://corporate.visa.com/en/sites/visa-perspectives/newsroom/visa-expands-stablecoin-settlement-adds-five-blockchains.html)). It shows multi-chain stablecoin settlement running as a pilot; it does not show bank-to-bank payment volume. The $7 billion figure is an annualized run rate, not cumulative volume.

### Which model fits which job (my reading, `INFERRED`)

| If the bank wants to... | The documented fit |
|---|---|
| Settle in its own deposit money | A deposit token (JPMorgan, Citi) |
| Share one euro token with other banks | A consortium e-money token (Qivalis) |
| Keep its own ledger and coordinate with other banks | A coordination ledger (Swift) |
| Run a private EVM ledger of its own, linked to a public chain | Rayls Sovereign plus the Public Chain, per Rayls' documentation (section 5) |

---

## 4. What I checked myself

All reads use read-only JSON-RPC (`eth_call`, `eth_getStorageAt`, `eth_getCode`, `eth_getBlockByNumber`, `eth_getTransactionReceipt`) or the public explorer API. I sent no transactions, connected no wallet and did not attempt a redemption. Scripts and raw outputs are in this repository ([section 7](#7-how-to-reproduce)).

### 4.1 Rayls: the USDr escrow, October to December 2026

[Rayls documents](https://docs.rayls.com/docs/public-chain-tokenomics) USDr as the Public Chain's gas token, pegged 1:1 and backed by USDC.e locked in an on-chain escrow. I read the escrow at [`0xD19A5e28FEd41FA289E92Ae61B9Bc5BD883DB0D2`](https://explorer.rayls.com/address/0xD19A5e28FEd41FA289E92Ae61B9Bc5BD883DB0D2) (an ERC-1967 proxy, implementation `USDrEscrow`), the USDC.e token at [`0x9001dbe4D68d36ab87923A2a9Dfb0c745fd25001`](https://explorer.rayls.com/token/0x9001dbe4D68d36ab87923A2a9Dfb0c745fd25001) (6 decimals) and USDr at [`0x0000000000000000000000000000000000000400`](https://explorer.rayls.com/token/0x0000000000000000000000000000000000000400) (18 decimals). My RPC reads returned chain ID 72957 (Rayls mainnet).

#### Snapshot comparison

| Metric | Oct 22–24, 2026 (`EXPLORER`, not pinned to a block) | 18 Dec 2026, block 16733454 (`RPC`) |
|---|---|---|
| USDC.e held by escrow | 26,027.421634 | 24,893.355360 |
| USDr total supply | 25,036.460262933504401529 | 23,902.393988933504401529 |
| Required backing (`requiredUsdceBacking()`) | 25,036.460262 | 23,902.393988 |
| Withdrawable surplus (`withdrawableSurplus()`) | 990.961372 | 990.961372 |
| USDC.e held ÷ USDr supply | 103.9581% | 104.1459% |


![USDr backing and supply comparison showing October and December snapshots, backing ratios and reconciliation results](assets/usdr-backing-analysis.svg)


- Block 16731238 was read at 19:16:58 UTC (hash `0x0acde2b0f1a6f388e6ef8d5bffe696172f223f67150a903b59489b244d69f98d`). A second read at block 16733454 (20:05:02 UTC, hash `0x53badbe7930261cf717d0ad60f10c696686da1b43dcf2e4c8c75406f21456cb7`) returned the same escrow balance and USDr supply. The corrected function calls confirmed circulating USDr, required backing and withdrawable surplus. Intermediate values between the two sampled blocks, about 48 minutes apart, were not checked.
- The second snapshot's internal checks all held: the escrow's `circulatingUsdr()` equals `totalSupply()` of USDr, required backing equals supply truncated to six decimals, and the surplus equals balance minus required backing. These show the contract is consistent with itself. They do not show that the wider backing arrangement is complete.
- My first December run reverted on two reads. I had used the wrong capitalization (`circulatingUSDr()` instead of `circulatingUsdr()`, `requiredUsdcEBacking()` instead of `requiredUsdceBacking()`). The explorer's Read as Proxy tab shows the correct names. The first run's output is kept unedited as [`data/usdr_snapshot_20261218T191705Z.json`](data/usdr_snapshot_20261218T191705Z.json); the corrected script and [pinned snapshot](data/usdr_snapshot_block_16733454.json) are in this repository.
- The October readings came from the explorer's read interface and were not tied to a block. The October figures are recorded here as my earlier observations, not as an independently reproducible October snapshot.

#### What moved the balances

On 18 Dec 2026 at 19:50:31 UTC I retrieved 276 USDC.e transfer records involving the escrow from the [Rayls explorer API](https://explorer.rayls.com/api/v2) (six pages of transfer records returned by the explorer API). Forty records met my filters: block 13185988 or later, from 24 Oct 2026 00:00 UTC to before 19 Dec 2026 00:00 UTC, using data available at retrieval. The exact time of the October snapshot is unknown.

| | Count | USDC.e |
|---|---:|---:|
| Incoming | 30 | 1,447.180390 |
| Outgoing | 10 | 2,581.246664 |
| Net | n/a | −1,134.066274 |

The net equals the change in both the escrow's USDC.e balance and USDr total supply between my two snapshots (exact integer arithmetic on the raw values). Both snapshots recorded a surplus of 990.961372 USDC.e. The ratio rose because supply was lower while the surplus stayed the same. This does not establish why the surplus exists. `EXPLORER`

For each of the 40 transactions I then decoded the ERC-20 `Transfer` events from the API's logs and compared amounts across the two tokens' decimals (6 and 18) using integers. The committed verification run was retrieved on 19 Dec 2026 at 16:04:58 UTC. All 30 incoming transfers had an equal USDr mint in the same transaction, and all 10 outgoing transfers had an equal USDr burn in the same transaction (0 mismatches, 0 errors). Minted 1,447.180390 less burned 2,581.246664 equals the −1,134.066274 change in USDr supply. `EXPLORER`


![USDr escrow transaction reconciliation showing 40 selected transactions, matching mint and burn events, exact reconciliation and RPC verification limitations](assets/usdr-escrow-reconciliation.svg)


Net change in escrow balance and USDr supply: −1,134.066274 each. The event matches are explorer-observed, with one outflow also confirmed by RPC.

Evidence: [raw transfer history](data/escrow_usdce_transfers_raw.json), [flow summary](data/escrow_flow_summary.json), [incoming transfers](data/escrow_incoming.json), [outgoing transfers](data/escrow_outgoing.json), [40 raw transaction log files](data/explorer_transaction_logs), [per-transaction matches](data/usdr_event_matches.json), [verification summary](data/usdr_event_summary.json) and [console output](evidence/usdr_event_verification.txt).

The ten outflows (UTC dates):

| Date (2026) | USDC.e out | USDr burned | Transaction |
|---|---:|---:|---|
| 25 Oct | 298 | 298 | [view](https://explorer.rayls.com/tx/0x5a6021292d0ab731af901d0141dcb2f1d995d6b0607e346939e2f450e01eab5e) |
| 25 Oct | 187 | 187 | [view](https://explorer.rayls.com/tx/0x74c3cadff64f2bb53830a8773bd099477f73f476aedee85cbd92f5dc6ce1d351) |
| 26 Oct | 2.109733 | 2.109733 | [view](https://explorer.rayls.com/tx/0x5c615b939648c4fb049da6a192ee5c1b0a356a717425968f06066ab9ae2e5cc4) |
| 5 Nov | 1 | 1 | [view](https://explorer.rayls.com/tx/0x512a7be0e31d8a587c9306884a52537300bf16df466127845ec6e5445a597d4e) |
| 5 Nov | 0.2 | 0.2 | [view](https://explorer.rayls.com/tx/0x7d42e1574af7c6e43c7e49ada79b34cc7b19f615bcaecf808276fa172976e144) |
| 13 Nov | 530 | 530 | [view](https://explorer.rayls.com/tx/0xabda9e7c617abd64d260acea1ae7f7b7b135ef090451abfb064f91bf2ee48c65) |
| 21 Nov | 500 | 500 | [view](https://explorer.rayls.com/tx/0xbc47129b0316b100fd8e0eda88f0478556deed88959862d6160c3874874d7038) |
| 7 Dec | 85.249559 | 85.249559 | [view](https://explorer.rayls.com/tx/0xfcf91f167ed52138d9899f1dba8fdc7e09814188032533ffdfd61aca4859342b) |
| 12 Dec | 4.411561 | 4.411561 | [view](https://explorer.rayls.com/tx/0x126b67cc3a2875beb1d5a3e4c9a9b23260bfcc82bd702839dece41d44b25645f) |
| 16 Dec | 973.275811 | 973.275811 | [view](https://explorer.rayls.com/tx/0x128287382639b654f9ba12ce215a0005933e376d9fb9c3a8bf869def418311a1) |
| Total | 2,581.246664 | 2,581.246664 | |

The explorer labels the outgoing recipient `USDrBridgeOut` and the incoming sender `USDrSwapComposer`. These are explorer labels.

#### One flow confirmed by RPC

A direct receipt for the 16 Dec transaction (Rayls block 16588344) shows 973.275811 USDr burned and 973.275811 USDC.e released from the escrow in one successful transaction. The USDC.e then passed through two contracts and was burned. I did not trace what happened on Ethereum afterwards. See the [RPC receipt output](evidence/dec16_receipt.txt).

#### Historical RPC coverage

The RPC at `mainnet-rpc.rayls.com` answered my December reads, including the receipt for the 16 Dec transaction. For the earlier range it returned less: a log scan from block 13185988 returned one incoming and one outgoing transfer (the outgoing one matches the 16 Dec entry above), a receipt request for an Oct 25 transaction returned null, and a historical storage read failed with an error reporting pruned state. Earlier history therefore comes from the explorer API, and the 40-transaction reconciliation is labelled `EXPLORER`. See the [historical RPC check](evidence/historical_rpc_limitation.txt).

#### Implementation history

The explorer returned 279 logs for the escrow on 18 Dec. They contain one EIP-1967 `Upgraded` event, dated 3 Jun 2026 (block 2222014), and its implementation address (`0x0A1688C05e9Fabf09108b9dbFD25266342b188dF`) matches the current implementation read from the proxy's storage slot. No later standard `Upgraded` event appears in the retrieved logs. I could not independently read the historical slot: the request at block 13185987 returned a pruned-state error referring to block 13185988. The October snapshot itself did not record a block. See the [upgrade summary](data/escrow_upgrade_summary.json) and [raw escrow logs](data/escrow_contract_logs_raw.json).

#### Control of minting

The escrow's `minterBurner()` returns `0x07e17e17e17e17e17e17e17e17e17e17e17e17e6`, the same address as in October, and it has contract code (122 bytes at block 16731238). Rayls' documentation describes a separate genesis minter role for foundation-controlled accounts, with a plan to revoke it over time ([Rayls docs](https://docs.rayls.com/docs/public-chain-tokenomics)). I did not establish who controls `minterBurner()` or whether that role has been revoked, and I do not link the two.

### 4.2 Qivalis EURqi on Ethereum

[Qivalis's release](https://qivalis.eu/press/news/qivalis-begins-phased-rollout-of-its-euro-denominated-e-money-token) says the contract address is published on its [smart contract list](https://qivalis.eu/trust-center/smart-contract-list). I used the address on that page and read the contract on 18 Dec 2026 at Ethereum block 26659527. The saved snapshot (with block hash and time) is [`data/eurqi_snapshot_block_26659527.json`](data/eurqi_snapshot_block_26659527.json). `RPC`

| Read | Result |
|---|---|
| Address | `0x19623909EaC8E64eeB147283Ced945EB23B15C36` |
| `name()` / `symbol()` | `qivalis EUR` / `EURqi` |
| `decimals()` | 6 |
| `totalSupply()` | 6,027.90 EURqi |
| EIP-1967 implementation slot | populated (`0x14ab161959c2e7da9b18690c3be060f5b44277fe`) |
| `paused()` | false |

This shows tokens have been issued, consistent with Qivalis's statement that the first phase is limited to issuance and redemption with onboarded partners. It does not show who holds them, what reserves back them or any interbank settlement volume. I did not independently verify the underlying reserve assets; Qivalis publishes its terms in its [white paper](https://qivalis.eu/trust-center/white-paper).

### 4.3 JPMorgan JPMD on Ethereum and Base

This section reports my 18 Dec 2026 reads of the Ethereum and Base JPMD contracts linked from [J.P. Morgan's JPM Coin page](https://www.jpmorgan.com/kinexys/jpm-coin).

| | Ethereum | Base |
|---|---|---|
| Contract | [`0xb2906cCED1b2c8330480414CeFA1eb52bDBd73A3`](https://etherscan.io/address/0xb2906cCED1b2c8330480414CeFA1eb52bDBd73A3) | [`0x7e0aedc93d9f898be835a44bfca3842e52416b82`](https://basescan.org/token/0x7e0AEdc93d9f898bE835A44BFcA3842E52416B82) |
| Block (hash) | 26659551 (`0x74430870a4e41afb7a7b3097be949786f4b741ef0c78d40988dbd20f6621addd`) | 72172265 (`0xe9acc1a24be5132013bb9d60d7bb1b609be35006e8cdc7d119fec04bd01142ac`) |
| Block time (UTC) | 20:13:35 | 20:13:48 |
| `decimals()` | 2 | 2 |
| `totalSupply()` | 0 | 1,001,000.00 JPMD (raw 100,100,000) |
| `paused()` | true | false |
| Implementation (EIP-1967 slot) | `0x390eae68465090e8a1e4b202b5ccb6ae3142583f` | `0x620244706ba6c771ec417662a0bfb6fe6d1c5ae2` |

See the saved snapshots for [Ethereum](data/jpmd_ethereum_block_26659551.json) and [Base](data/jpmd_base_block_72172265.json). At these blocks, the Ethereum contract was paused with zero supply, while Base had 1,001,000.00 JPMD outstanding. Supply does not measure payment volume; transfers between holders can leave it unchanged. I did not refresh transfer history or determine why the Ethereum contract was paused at that block.

![Institutional token contract observations comparing JPMD on Ethereum and Base with EURqi on Ethereum using pinned RPC snapshots](assets/institutional-token-contracts.svg)

---

## 5. Where Rayls fits

I separate what Rayls says from what I checked.

### What Rayls documents

According to its documentation, [Rayls](https://rayls.com/?utm_source=github&utm_medium=community&utm_campaign=the_rail) offers Rayls Sovereign, an institution-operated private EVM ledger; Rayls Private Networks, which connect institutions' ledgers; and a public EVM Layer 1, the Rayls Public Chain, whose gas token is USDr ([Rayls](https://www.rayls.com/what-is-rayls), [docs](https://docs.rayls.com/docs/public-chain-tokenomics)). The docs' [tokenised-deposit page](https://docs.rayls.com/docs/rayls-node-use-cases-tokenised-deposit) describes how an institution can mint a token on its own node, set transfer rules and use it locally or across a Private Network. In the [Private Networks documentation](https://docs.rayls.com/docs/rayls-private-networks), a shared Hyperledger Besu chain, the Private Network Hub, links the participating institutions' ledgers.

### What I checked

Only the public-chain stablecoin mechanism: the USDr escrow, its flows and its mint-and-burn behaviour (section 4.1). For all 40 selected transfers, the explorer logs showed an equal USDr mint or burn in the same transaction. One outgoing transfer was also checked by RPC receipt.

### How it compares

Rayls is a different kind of option from the three bank models above. JPMorgan, Qivalis and Swift each offer a specific token or ledger with named bank participants. Rayls offers infrastructure on which an institution could build its own, which is why it appears here as a fourth category. I did not test a bank-to-bank payment on Rayls Sovereign or a Private Network, and I did not compare costs or throughput on any chain.

### Privacy note

Rayls describes Enygma Public as keeping payments confidential while a designated auditor can still read them: shielded from the public, not from the auditor. Enygma Public is a testnet pilot ([Enygma Public docs](https://docs.rayls.com/docs/enygma-public)). I did not test Enygma in this investigation.

---

## 6. What this covers and what it does not

This covers the on-chain state of the USDr escrow, the EURqi contract and the two JPMD contracts at the blocks above, and the selected escrow flows between 24 Oct and 18 Dec 2026. It does not establish a ranking of chains by settlement speed, cost or risk. It does not cover:

- Which model any given bank should choose. That depends on its regulators, jurisdictions and existing systems, which this research does not see.
- That any bank is using a given chain at scale. Token supply and contract state are not payment volume.
- The Ethereum side of USDr backing. I did not establish the assets attributable to Rayls on Ethereum.
- USDr redemption. I did not redeem, and I did not trace the Ethereum leg of the 16 Dec flow.
- Who controls `minterBurner()`, or whether the genesis minter role in Rayls' documentation has been revoked.
- Why the JPMD contract on Ethereum was paused at the recorded block.
- Earlier Rayls history from RPC. I took it from the explorer: the RPC returned two transfer logs for the range, a null historical receipt and a pruned-state error for a historical storage read, so the 40-transaction flow reconciliation is explorer-observed.
- That every Swift pilot bank has transacted. I rely on the HSBC and Standard Chartered announcements for the first live transaction only.
- Any bank's reserves or liabilities. Token supply is not a balance-sheet reconciliation.
- Anything after the timestamps recorded for each read. These are snapshots.
- Scope: this is a read-only, snapshot-based investigation. It is not a security audit, a proof of reserves, a legal assessment or a test of any institution's internal controls.

---

## 7. How to reproduce

```text
.
├── README.md
├── LICENSE
├── scripts/
│   ├── usdr_snapshot_pinned.py     pinned read of the USDr escrow (balance, supply, backing, surplus)
│   ├── usdr_explorer.py            explorer-API retrieval and window totals (30 in / 10 out)
│   ├── usdr_verify_events.py       per-transaction USDr mint/burn matching
│   ├── usdr_flows.py               RPC transfer and receipt checks
│   ├── usdr_upgrade_check.py       Upgraded-event and implementation-slot check
│   ├── jpmd_snapshot.py            JPMD supply, pause state and implementation on Ethereum and Base
│   └── eurqi_snapshot.py           EURqi read
├── data/
│   ├── explorer_transaction_logs/  40 transaction log JSON files
│   ├── usdr_event_matches.json      per-transaction verification
│   ├── usdr_event_summary.json      counts of flow, mint and burn matches
│   └── ...                          snapshots, raw transfers and hash lists
└── evidence/                       RPC receipts and saved console outputs
```

1. `pip install requests pycryptodome`
2. Set the RPC URLs at the top of each script. Do not commit RPC URLs that contain API keys.
3. From the repository root, run `python scripts/usdr_snapshot_pinned.py`, `python scripts/usdr_explorer.py`, `python scripts/usdr_verify_events.py`, `python scripts/usdr_upgrade_check.py`, `python scripts/eurqi_snapshot.py` and `python scripts/jpmd_snapshot.py`. Check the scripts for their output paths and any input-file requirements. New snapshots will refer to current blocks unless configured otherwise. Use a separate working copy for reruns to preserve the original evidence.
4. To attempt the historical RPC scan, run `python scripts/usdr_flows.py logs 13185988 16733454`. The explorer results are the source for the 40-transaction sample. For the December 16 receipt, run `python scripts/usdr_flows.py receipts data/hashes_dec16.txt`.

### Evidence to inspect before rerunning

| Check | Script | Saved evidence |
|---|---|---|
| USDr escrow snapshots | [usdr_snapshot_pinned.py](scripts/usdr_snapshot_pinned.py) | [First December read](data/usdr_snapshot_20261218T191705Z.json), [pinned read](data/usdr_snapshot_block_16733454.json) |
| USDC.e transfer flow totals | [usdr_explorer.py](scripts/usdr_explorer.py) | [Raw transfers](data/escrow_usdce_transfers_raw.json), [flow summary](data/escrow_flow_summary.json) |
| Matching USDr mint and burn events | [usdr_verify_events.py](scripts/usdr_verify_events.py) | [Raw logs](data/explorer_transaction_logs), [transaction matches](data/usdr_event_matches.json), [summary](data/usdr_event_summary.json), [console output](evidence/usdr_event_verification.txt) |
| RPC cross-check for 16 Dec and historical coverage | [usdr_flows.py](scripts/usdr_flows.py) | [Receipt](evidence/dec16_receipt.txt), [historical check](evidence/historical_rpc_limitation.txt), [16 Dec hash](data/hashes_dec16.txt) |
| Proxy implementation history | [usdr_upgrade_check.py](scripts/usdr_upgrade_check.py) | [Raw escrow logs](data/escrow_contract_logs_raw.json), [upgrade summary](data/escrow_upgrade_summary.json) |
| EURqi contract | [eurqi_snapshot.py](scripts/eurqi_snapshot.py) | [Ethereum snapshot](data/eurqi_snapshot_block_26659527.json) |
| JPMD contracts | [jpmd_snapshot.py](scripts/jpmd_snapshot.py) | [Ethereum snapshot](data/jpmd_ethereum_block_26659551.json), [Base snapshot](data/jpmd_base_block_72172265.json) |

To check the arithmetic without making any network requests, run the following from the repository root:

```python
import json
from pathlib import Path

data = Path("data")
flow = json.loads((data / "escrow_flow_summary.json").read_text(encoding="utf-8-sig"))
events = json.loads((data / "usdr_event_summary.json").read_text(encoding="utf-8-sig"))
snap = json.loads((data / "usdr_snapshot_block_16733454.json").read_text(encoding="utf-8-sig"))

net = int(flow["incoming_raw"]) - int(flow["outgoing_raw"])
assert net == int(flow["net_raw"]) == -1134066274
assert net == int(snap["usdce_balance_raw"]) - 26027421634
assert net * 10**12 == int(snap["usdr_supply_raw"]) - 25036460262933504401529
assert events["unique_transactions"] == events["flow_matches"] == 40
assert events["mint_matches"] == flow["incoming_count"] == 30
assert events["burn_matches"] == flow["outgoing_count"] == 10
assert events["mint_mismatches"] == events["burn_mismatches"] == events["errors"] == 0
assert len(list((data / "explorer_transaction_logs").glob("0x*.json"))) == 40
print("Saved summary, snapshot and file-count checks passed.")
```

This checks arithmetic and agreement between the saved summaries and the archived file count. It does not independently decode the event logs. Use the raw logs and event verification script to inspect the individual matches.

Escrow function selectors are computed from the names `circulatingUsdr()`, `requiredUsdceBacking()` and `withdrawableSurplus()`. Some public RPCs reject historical `eth_getLogs` or return pruned-state errors; an unavailable result must not be read as zero activity.

---

## 8. Sources

### Issuer and bank publications

1. J.P. Morgan, "JPM Coin goes live on Ethereum", 19 Oct 2026: https://www.jpmorgan.com/payments/newsroom/jpm-coin-live-on-ethereum
2. Citi, Citi Token Services expansion, 28 Sep 2026: https://www.citigroup.com/global/news/press-release/2026/citi-token-services-expands-global-footprint-japan-united-arab-emirates
3. Swift, blockchain ledger ready for use, July 2026: https://www.swift.com/about-us/media-centre/press-releases/swifts-blockchain-ledger-ready-use-17-banks-set-pioneer-tokenised-cross-border-payments-trusted-global-infrastructure
4. HSBC, "HSBC and Standard Chartered execute first live tokenised deposit transaction on Swift's blockchain-based ledger", Aug 2026: https://www.about.hsbc.com.hk/news-and-media/hsbc-and-standard-chartered-execute-first-live-tokenised-deposit-transaction-on-swifts-blockchain
5. Standard Chartered, same transaction: https://www.sc.com/EN/press-release/standard-chartered-and-hsbc-execute-first-live-tokenised-deposit-transaction-on-swifts-blockchain-based-ledger
6. Qivalis, "Qivalis begins phased rollout of its euro-denominated e-money token", 8 Dec 2026: https://qivalis.eu/press/news/qivalis-begins-phased-rollout-of-its-euro-denominated-e-money-token
7. Qivalis, smart contract list: https://qivalis.eu/trust-center/smart-contract-list
8. Qivalis, white paper: https://qivalis.eu/trust-center/white-paper
9. Visa, "Visa adds five blockchains for stablecoin settlement", 29 Apr 2026: https://corporate.visa.com/en/sites/visa-perspectives/newsroom/visa-expands-stablecoin-settlement-adds-five-blockchains.html

### Rayls

10. Rayls docs, Public Chain Tokenomics: https://docs.rayls.com/docs/public-chain-tokenomics
11. Rayls docs, Tokenised deposits and stablecoins on Rayls Sovereign: https://docs.rayls.com/docs/rayls-node-use-cases-tokenised-deposit
12. Rayls, "What is Rayls?": https://www.rayls.com/what-is-rayls
13. Rayls docs, Private Networks: https://docs.rayls.com/docs/rayls-private-networks
14. Rayls docs, Enygma Public: https://docs.rayls.com/docs/enygma-public

### Explorers and on-chain data

15. Rayls explorer, USDr escrow: https://explorer.rayls.com/address/0xD19A5e28FEd41FA289E92Ae61B9Bc5BD883DB0D2
16. Rayls explorer, USDC.e token: https://explorer.rayls.com/token/0x9001dbe4D68d36ab87923A2a9Dfb0c745fd25001
17. Rayls explorer, USDr token: https://explorer.rayls.com/token/0x0000000000000000000000000000000000000400
18. J.P. Morgan, JPM Coin product page: https://www.jpmorgan.com/kinexys/jpm-coin
19. Etherscan, JPMD proxy: https://etherscan.io/address/0xb2906cCED1b2c8330480414CeFA1eb52bDBd73A3
20. BaseScan, JPMD token: https://basescan.org/token/0x7e0AEdc93d9f898bE835A44BFcA3842E52416B82

*Corrections welcome through a GitHub issue on this repository.*
