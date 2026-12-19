# What is the best blockchain for RWA tokenization in 2026?

There is no single best blockchain for RWA tokenization in 2026, because the right chain depends on what the issuer needs most.

Ethereum holds the most tokenized RWA value. In my December 19, 2026 test, Rayls Public Chain had the fastest finality (1.29s), and Rayls Private Networks are for banks that need private balances.

![What is the best blockchain for RWA tokenization in 2026? The Compliance Officer's RWA Test, 68 of 68 live checks](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/cover-medium.png)

As of December 19, 2026, I ran the Compliance Officer's RWA Test (`verify.py`, [GitHub repo](https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026)), the same read-only compliance and privacy test across eight live RWA token deployments on five chains spanning three virtual-machine architectures (EVM: Ethereum, Avalanche, Rayls; Stellar; and Solana). All 68 checks passed, and every raw output is SHA-256 hashed so anyone can rerun it with one command.

A PASS here means the live read-only check ran and recorded the on-chain state. It is not a compliance grade for any token or chain. NF02 and NF03 are TokenOne's other two debentures on Rayls.

Key takeaways

- Ethereum holds $10.90B of the $22.38B on the RWAWeekly board (December 17, 2026), about 49% ([RWAWeekly](https://rwaweekly.io/compare/tokenised-rwas-by-blockchain/)).
- The four issuer families enforce transfer gates (who may transact) in three different ways.
- NF01, a TokenOne debenture on Rayls Public Chain, BUIDL (Ethereum and Avalanche) and OUSG reject a brand-new wallet in live `eth_call` simulations.
- BENJI enforces `auth_required` on Stellar, and BUIDL on Solana uses Token-2022's `transferHook` and `permanentDelegate`.
- The privacy test found one check that fails on every public chain: who may read balances.
- Unauthenticated public RPC reads returned one wallet holding 10M NF01 on Rayls Public Chain, one wallet holding 55.3M BUIDL on Ethereum, one wallet holding 272.0M BUIDL on Avalanche, one wallet holding 133.0M BUIDL on Solana and one Stellar account holding 310.3M BENJI. Rayls Public Chain is public by design, like the other four. Rayls' answer for bank balances is Private Networks ([docs.rayls.com](https://docs.rayls.com/docs/rayls-private-networks?utm_source=medium&utm_medium=community&utm_campaign=the_rail)). The dollar values of these BUIDL and BENJI balances assume $1 per token (par value).
- On Rayls, the finalized block was the latest block (1.29s finality, 0s lag, fastest of all five chains tested).
- An NF01 transfer on Rayls cost $0.0030 in USDr dollar-priced gas.

## Which blockchains hold the most tokenized RWAs in 2026?

Ethereum leads by a wide margin, Stellar is second, and the rest of the market is spread across more than a dozen chains. Rayls launched its public chain on April 30, 2026, and reports live RWA figures on the Rayls Transparency Portal ($6.1M as of December 17, 2026).

As of December 17, 2026, the RWAWeekly board tracks 17 chains with at least $1M in tokenized RWAs: Ethereum $10.90B, Stellar $4.21B, BNB Chain $3.41B, Solana $1.80B, Arbitrum $877.8M and Avalanche $588.4M ([RWAWeekly chains](https://rwaweekly.io/chains/)). BlackRock's first blockchain report, released December 2, 2026, puts Ethereum at about 51% of tokenized real-world assets ([Memeburn on the BlackRock report](https://memeburn.com/blackrocks-first-blockchain-report-ranks-7-networks/)).

Rayls isn't on the RWAWeekly board yet (as of December 19, 2026). The Rayls Transparency Portal shows $6.1M in tokenized RWAs (as of December 17, 2026) on the Rayls Public Chain, which has been live since 30 April 2026 ([Rayls blog, mainnet launch](https://www.rayls.com/blog/rayls-public-chain-mainnet-launches?utm_source=medium&utm_medium=community&utm_campaign=the_rail), [Rayls Transparency Portal](https://dapp.rayls.com/transparency?utm_source=medium&utm_medium=community&utm_campaign=the_rail)). TokenOne's NF01, NF02 and NF03 debentures there are worth R$35M at issue ([Rayls blog](https://www.rayls.com/blog/tokenone-tokenised-brazilian-credit-rayls-public-chain?utm_source=medium&utm_medium=community&utm_campaign=the_rail)).

![Where tokenized RWAs live today: RWAWeekly top 8 chains, plus the Rayls Transparency Portal as a separate source](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/chart-rwa-market.png)

**Table 1. RWA market and where the cash leg settles (RWAWeekly figures as of December 17, 2026)**

| Chain | Tokenized RWA value (source) | Real deployments | Where the cash leg settles |
| --- | --- | --- | --- |
| Ethereum | $10.90B (RWAWeekly) | BlackRock BUIDL, Ondo OUSG, EIB EUR 100m digital bond (2021) | Stablecoins. Circle's smart contract lets BUIDL holders swap shares for USDC, 24/7. The EIB bond was selected by Banque de France for its CBDC experiments |
| Stellar | $4.21B (RWAWeekly) | Franklin Templeton BENJI | Off-chain, through the fund. BENJI shares live on Stellar, and redemptions wait for a business day (Alea) |
| Solana | $1.80B (RWAWeekly) | BlackRock BUIDL (365.86M tokens live on Token-2022 in my test) | USDC / stablecoins on Solana; Token-2022 transfer hooks gate secondary moves |
| Avalanche | $588.4M (RWAWeekly) | BlackRock BUIDL (319.50M tokens on-chain in my test) | Same as BUIDL on Ethereum |
| Canton | Not on the RWAWeekly board | Broadridge Distributed Ledger Repo: $397B average daily repo volume in November 2026, $7.7T settled that month | Bank-to-bank repo and collateral between permissioned participants |
| Rayls | $6.1M (Rayls Transparency Portal, as of December 17, 2026) | TokenOne debentures (R$35M), Capitare receivables (announced Dec 15, 2026), Núclea (close to R$1B on a Rayls Private Network) | USDr is the dollar gas token on the public chain. The Rayls Private Networks docs describe Enygma DvP, which swaps Enygma tokens for ERC-721 or ERC-1155 tokens in one settlement on the Hub (Enygma Public is a testnet pilot) |

Sources: [RWAWeekly](https://rwaweekly.io/chains/), [Circle](https://www.circle.com/pressroom/circle-announces-usdc-smart-contract-for-transfers-by-blackrocks-buidl-fund-investors), [EIB](https://www.eib.org/en/press/all/2021-141-european-investment-bank-eib-issues-its-first-ever-digital-bond-on-a-public-blockchain), [Alea](https://alearesearch.io/newsletters/benji-first-tokenized-treasuries), [Broadridge](https://www.prnewswire.com/news-releases/broadridges-distributed-ledger-repo-reaches-record-397-billion-in-average-daily-volume-in-november-302956413.html), [Rayls docs](https://docs.rayls.com/docs/rayls-private-networks?utm_source=medium&utm_medium=community&utm_campaign=the_rail), [Núclea AMA recap](https://www.rayls.com/blog/nuclea-rayls-ama-recap?utm_source=medium&utm_medium=community&utm_campaign=the_rail).

## What does a compliance officer check on an RWA token?

Six questions: is the supply real, can a stranger receive the token (who may transact), can the issuer freeze it, can the issuer move or claw it back, can the issuer pause it, and can a stranger read holder balances (who may read). I also check whether the contract is upgradeable and what kind of key controls it.

The Compliance Officer's RWA Test asks every token the same questions, live across EVM, Stellar, and Solana:

1. Supply. Read `totalSupply` at the address the issuer publishes, and reconcile it with the issuer's own figure where one exists.
2. Who may transact (receive gate). On EVM, simulate a real `transfer` with `eth_call` from a live holder to a brand-new random wallet, record the exact revert, and run a passing control to an approved wallet. On Stellar, check `auth_required`. On Solana, check the Token-2022 `transferHook` extension.
3. Freeze. Check the freeze function in deployed bytecode (`setFrozenTokens`, lock manager), Stellar `auth_revocable`, or Solana `freezeAuthority`.
4. Forced transfer or recovery. Check `forcedTransfer`, `seize`, admin burn, Stellar `auth_clawback_enabled`, or Solana Token-2022 `permanentDelegate` ([Solana docs](https://solana.com/docs/tokens/extensions)).
5. Pause, cost and finality. Read the pause flag, and measure block/slot time, gap to the finalized head, and USD cost of a transfer on each chain.
6. Who may read (public balance visibility). Issue an unauthenticated read-only RPC / Horizon call with zero API keys or credentials to prove whether any competitor can read exact holder balances.

It makes no transactions and uses no keys. Every EVM call is pinned to one block per chain.

## What did the live test find?

All five public chains gate who may transact. None hides balances from a public RPC read.

![The Compliance Officer's RWA Test scorecard: 68 of 68 checks across 8 live token deployments on 5 chains and 3 VMs](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/scorecard.png)

**Table 2. Live compliance and privacy scorecard (December 19, 2026, 06:25 UTC, 68/68 checks PASS; PASS = check ran.)**

| Token (chain) | Live supply | Who may transact? (fresh wallet) | Passing control | Freeze | Forced move | Code / admin key | Who may read? (unauthenticated public RPC) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| NF01 (Rayls) | 10,000,000 | Reverts: `CannotTransfer` | OK, 61,788 gas | `setFrozenTokens` | `forcedTransfer` | Not upgradeable | Public read: 10,000,000 NF01 (`0x9B170C46..`) |
| NF02 / NF03 (Rayls) | 20,000,000 / 5,000,000 | Transfer permitted at pinned block (check ran) | OK, 37,214 gas | `setFrozenTokens` | `forcedTransfer` | Not upgradeable | Public read: 20,000,000 NF02 / 5,000,000 NF03 |
| BUIDL (Ethereum) | 160,568,860.08 | Reverts: "Wallet not in registry service" | OK, 1,719,524 gas | Investor lock | `seize` | Upgradeable DS proxy; owner is an EOA | Public read: 55,269,639.12 BUIDL (`0xed71aa0d..`) |
| BUIDL (Avalanche) | 319,504,867.48 | Reverts: "Wallet not in registry service" | OK, 625,180 gas | Investor lock | `seize` | ERC-1967 proxy; same owner EOA | Public read: 272,014,216.25 BUIDL (`0x76a38a6a..`) |
| BUIDL (Solana) | 365,859,989.80 | Token-2022 `transferHook` (`FsE8mCJy..`) | Protocol-level hook | `freezeAuthority` | `permanentDelegate` | Token-2022 mint; authority is a program-owned PDA (`7tXjmbkZ..`) | Public read: 133,027,426.06 BUIDL (`HYP6YSsagb..`) |
| OUSG (Ethereum) | 1,089,154.83 | Reverts: "`to` address must be KYC'd to receive tokens" | OK, 79,823 gas | Via KYC registry, not on token | Admin burn only | EIP-1967 proxy; admin is a contract | Public read: 336,339.56 OUSG (`0x1dD7950c..`) |
| BENJI (Stellar) | 1,030,029,236.56 authorized | `auth_required`: 1,413 authorized, 1,191 unauthorized | n/a | `auth_revocable` | `auth_clawback_enabled` | Issuer account with 15 signers, high threshold 6 | Public read: 310,269,213.22 BENJI (`GAHPQ5V26V..`) |

Contracts: [NF01](https://explorer.rayls.com/token/0x36f480c489F4cF6AAcF91C7605504a840060e376?utm_source=medium&utm_medium=community&utm_campaign=the_rail), [NF02](https://explorer.rayls.com/token/0x424CdECec00bfe64be85F2d53A3e49Ee28d05F05?utm_source=medium&utm_medium=community&utm_campaign=the_rail), [NF03](https://explorer.rayls.com/token/0x6A05c0A11AAe5366F0A2520695b516ff6372f26c?utm_source=medium&utm_medium=community&utm_campaign=the_rail), [BUIDL Ethereum](https://etherscan.io/token/0x7712c34205737192402172409a8F7ccef8aA2AEc), [BUIDL Avalanche](https://snowtrace.io/token/0x53FC82f14F009009b440a706e31c9021E1196A2F), [BUIDL Solana](https://solscan.io/token/GyWgeqpy5GueU2YbkE8xqUeVEokCMMCEeUrfbtMw6phr), [OUSG](https://etherscan.io/token/0x1B19C19393e2d034D8Ff31ff34c81252FcBbee92), [BENJI issuer](https://horizon.stellar.org/accounts/GBHNGLLIE3KWGKCHIKMHJ5HVZHYIK7WTBE4QF5PLAKL4CJGSEU7HZIW5). Addresses match [BlackRock's official list](https://www.blackrock.com/corporate/compliance/scams-and-fraud/blackrock-token-addresses) and [Ondo's docs](https://docs.ondo.finance/addresses).

Findings:

- TokenOne's supply reconciles exactly. NF01, NF02 and NF03 add up to 35,000,000, matching the R$35M Rayls published for the three debentures, assuming 1 token = R$1.
- On NF01 the rule lives in the token's compliance module. The module is a verified `ComplianceModuleV2` with KYC, allowlist and attestation functions. A brand-new wallet gets `canReceive = false`, and the transfer reverts with `CannotTransfer`, while the passing control to an approved wallet succeeds.
- On Solana, BUIDL's controls sit under a program-owned PDA. On Ethereum and Avalanche the owner is an EOA. BUIDL's `owner()` on Ethereum and Avalanche is `0xe01605f6..`. BUIDL on Solana (`GyWgeqpy5GueU2YbkE8xqUeVEokCMMCEeUrfbtMw6phr`, 365.86M supply) runs on `spl-token-2022` with `transferHook`, `freezeAuthority` and `permanentDelegate` anchored to a program-owned PDA (`APm3MWbX..`, owned by program `7tXjmbkZ..`) rather than a plain keypair.
- The token contracts on Rayls are not upgradeable proxies (the EIP-1967 implementation slot is empty). Their `setFrozenTokens` and `forcedTransfer` functions are the same class of regulated-asset controls that BUIDL, BENJI and OUSG have (investor lock and `seize`, Stellar `auth_revocable` and `auth_clawback_enabled`, and admin burn). BUIDL (EVM) and OUSG are upgradeable proxies, which lets their issuers change the logic later.
- BENJI does it at the account level. Stellar's issuer flags make every holder need authorization, let the issuer freeze a holder, and let it claw back, controlled by a 15-signer multisig (high threshold 6).
- Gas shows how much work each compliance check does. The passing BUIDL transfer needed 1,719,524 gas on Ethereum ($0.1870) and 625,180 gas on Avalanche ($0.0288). The NF01 transfer on Rayls needed 61,788 gas ($0.0030).

![Real terminal: python3 verify.py, 68 of 68 checks PASS across 5 chains and 5 of 5 SHA-256 hashes verified](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/terminal-pass.png)

![Real terminal: eth_call revert reasons, Solana Token-2022 extensions, 5-chain who-may-read public exposure, and sha256sum -c](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/terminal-proof-hashes.png)

Narrated walkthrough: [watch the live run](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/walkthrough.mp4)

## How do Ethereum, Avalanche, Stellar, Solana and Rayls compare on finality and transfer cost?

I measured each figure live through public RPC on December 19, 2026. On Ethereum, Avalanche and Rayls, time to finality is the average block time plus the gap between the latest block and the block the RPC marks `finalized`. On Solana, it is the average slot time plus the gap between the processed slot and the finalized slot. On Stellar, a closed ledger is final, so the figure is the ledger close time.

Rayls finalized fastest in this measurement (1.29s with a 0s lag), Solana followed at 2.17s, Stellar closed a final ledger every 5.00s, Avalanche's public RPC finalized head trailed by 5 blocks (8.00s total), and Ethereum's finalized head trailed the latest block by 16 minutes. Basic transfers cost fractions of a cent everywhere, but a compliant EVM token transfer costs much more on Ethereum.

Measured live on December 19, 2026:

- Rayls: 1.29-second blocks, and the finalized block was the latest block (0-second lag). Gas is paid in USDr, the native gas token of the Rayls Public Chain, which is pegged 1:1 to the US dollar and backed by USDC bridged from Ethereum ([Rayls docs](https://docs.rayls.com/docs/public-chain-tokenomics?utm_source=medium&utm_medium=community&utm_campaign=the_rail)). A basic transfer cost $0.0010 and the NF01 transfer $0.0030. The portal shows an average transaction cost of $0.0029 ([Rayls Transparency Portal](https://dapp.rayls.com/transparency?utm_source=medium&utm_medium=community&utm_campaign=the_rail)).
- Solana: 0.217-second slots, with the finalized head 9 slots (1.95s) behind processed, 2.17s total to finality. Base 1-signature fee (5,000 lamports) cost $0.0003 using Chainlink's on-chain SOL/USD feed ($59.86, read at 06:25 UTC on December 19, 2026, [Chainlink data feeds](https://data.chain.link/)).
- Stellar: 5.00-second ledgers, final on close under the Stellar Consensus Protocol. Median fee was 100 stroops, about $0.0000012 at the live Stellar DEX XLM/USDC mid.
- Avalanche: 1.00-second average block time over the last 100 blocks. At the pinned latest block 103,523,006 (06:24:41 UTC), the public RPC's `finalized` head was block 103,523,001 (06:24:34 UTC), 5 blocks back but 7 seconds earlier by block timestamp, because those 5 blocks averaged 1.4s each rather than the 1.00s average. Adding the 1.00s average block time gives 8.00s total. That 8.00s is the finalized-head lag the public RPC showed at the pinned block. Avalanche's own docs describe Snowman consensus as giving sub-second, immutable finality, with about 1 second acceptance latency, so read 8.00s as an RPC lag, not as Avalanche's consensus finality ([Avalanche docs](https://build.avax.network/docs/primary-network/avalanche-consensus)). A basic transfer cost $0.0010 and the BUIDL transfer $0.0288.
- Ethereum: 12.00-second blocks, with the finalized head 81 blocks behind (972s lag, 984s total, about 16 minutes). A basic transfer cost $0.0023, OUSG $0.0087, and BUIDL $0.1870.

![Time to finality and USD cost per transfer across Rayls, Solana, Stellar, Avalanche and Ethereum](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/chart-fee-finality.png)

## Why is public compliance only half the test?

Public chains control who may transact through whitelists, transfer hooks, issuer flags, freeze and clawback. They do not hide balances from a public RPC read. With zero credentials, `verify.py` read one Stellar account holding 310.3M BENJI, one Avalanche wallet holding 272.0M BUIDL, one Solana wallet holding 133.0M BUIDL, one Ethereum wallet holding 55.3M BUIDL, and wallets on Rayls Public Chain holding 5M to 20M TokenOne debentures. Rayls Public Chain is public by design, like the other four. Rayls' answer for bank balances is Private Networks (docs.rayls.com). The dollar values of the BENJI and BUIDL balances assume $1 per token (par value).

For open funds or transparent public credit, public readability is fine. For a commercial bank managing client deposits, treasury repo, or corporate receivables, most banks will not accept exposing exact positions to anyone reading a public RPC. Banks use two privacy models:

- Canton uses sub-transaction privacy: each participant sees only the parts of a transaction they are party to ([Canton privacy docs](https://docs.canton.network/overview/learn/privacy-model)). Broadridge's Distributed Ledger Repo on Canton averaged $397B a day in November 2026 ($7.7T settled that month, [Broadridge](https://www.prnewswire.com/news-releases/broadridges-distributed-ledger-repo-reaches-record-397-billion-in-average-daily-volume-in-november-302956413.html)).
- Rayls combines a public EVM chain with Rayls Private Networks: each institution runs its own Sovereign chain (keeping client balances local), settles cross-bank delivery-versus-payment through the Private Network Hub using Enygma, where transfers are private from the other members and visible to the auditor (the Private Network operator's governance services and Auditor Explorer, a web interface for searching decrypted cross-chain transactions) ([Rayls Private Networks docs](https://docs.rayls.com/docs/rayls-private-networks?utm_source=medium&utm_medium=community&utm_campaign=the_rail)). Enygma Public, the public-chain version, is a testnet pilot.

![Capitare receivables deal flow on Rayls and who sees what across Public Chain, Sovereign chain, Hub and Auditor Explorer](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/deal-flow.png)

In production on Rayls, Núclea has tokenized close to R$1B of Brazilian receivables on a Rayls Private Network since June 2024 ([Núclea AMA recap](https://www.rayls.com/blog/nuclea-rayls-ama-recap?utm_source=medium&utm_medium=community&utm_campaign=the_rail)), and on December 15, 2026 Rayls announced Capitare's WhatsApp-to-onchain invoice-advance workflow ([Rayls on X](https://x.com/RaylsLabs/status/2132875148672065955)).

## Bottom-line verdict: which chain fits which issuer?

**Table 3. Compliance officer's decision matrix**

| If you need | Best fit | Evidence from this test and primary sources |
| --- | --- | --- |
| The most tokenized RWA value and DeFi reach | Ethereum | $10.90B of tokenized RWAs; BUIDL and OUSG gates enforced; 24/7 USDC swap route for BUIDL (trade-off: 16-minute finality lag, public balances) |
| Fund shares across many retail/institutional wallets with account-level issuer flags | Stellar | BENJI issuer: `auth_required`, `auth_revocable`, `auth_clawback_enabled` under 15-signer multisig; 5.0s final ledgers; $0.0000012 fee (trade-off: public balances) |
| High-throughput non-EVM settlement with protocol-level token extensions | Solana | BUIDL-SOL (365.86M supply) uses Token-2022 `transferHook`, `freezeAuthority`, `permanentDelegate` under a program-owned PDA; 2.17s finality; $0.0003 fee (trade-off: public balances) |
| Fast EVM transfers with established Securitize DS deployment | Avalanche | BUIDL live (319.50M supply) with the same registry gate; 8.0s public RPC finalized-head lag; $0.0288 compliant transfer (trade-off: AVAX gas, public balances) |
| Bank-to-bank repo and collateral with sub-transaction privacy | Canton | $397B average daily repo on Broadridge DLR in November 2026; per-party encrypted views (trade-off: non-EVM, permissioned network) |
| EVM finality in 1.29s, dollar gas, contract-level compliance, and a private ledger for each bank | Rayls | 1.29s finality (0s lag); $0.0010–$0.0030 USDr gas; NF01 `CannotTransfer`, `setFrozenTokens`, `forcedTransfer`; Rayls Private Networks with Enygma DvP for private balances, per the Rayls Private Networks docs (Enygma Public is a testnet pilot); Núclea and Capitare are Rayls production deployments |

**Table 4. The four-requirement gap, split by what was tested live and what comes from docs**

| Requirement | Ethereum | Avalanche | Stellar | Solana | Canton (docs only) | Rayls Public Chain (tested live) | Rayls Private Networks (docs only) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Sub-2s deterministic finality | No (972s lag, 984s total) | No on the RPC lag (8.0s finalized-head lag; docs say sub-second consensus finality) | No (5.0s) | Close (2.17s) | From docs, not tested | Yes (1.29s, 0s lag) | From docs, not tested |
| EVM smart-contract compatibility | Yes | Yes | No | No | No | Yes | From docs, not tested |
| Dollar-priced predictable gas | No (ETH) | No (AVAX) | No (XLM) | No (SOL) | Fee model: from docs, not tested | Yes (USDr, pegged 1:1 to USD) | From docs, not tested |
| Confidential balances | No (public) | No (public) | No (public) | No (public) | Yes (from docs, not tested) | No (public, like the other 4 public chains) | Yes (private ledger per bank; from docs, not tested here) |

Ethereum still holds the most tokenized RWA value ($10.90B as of December 17, 2026). No single column in Table 4 has all four. Rayls Public Chain was tested live on three. The fourth, private balances, comes from the Rayls Private Networks docs.

## How can you check this yourself?

Run one command. The script is standard-library Python, read-only, uses no API keys, and finishes in about a minute.

```
git clone https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026
cd rayls-w7-rwa-2026
python3 verify.py
python3 show_proof.py
sha256sum -c hashes.sha256
```

For Rayls, which isn't on the RWAWeekly board yet (as of December 19, 2026), you can also check by hand: open the [Rayls Transparency Portal](https://dapp.rayls.com/transparency?utm_source=medium&utm_medium=community&utm_campaign=the_rail), then the [NF01 token page](https://explorer.rayls.com/token/0x36f480c489F4cF6AAcF91C7605504a840060e376?utm_source=medium&utm_medium=community&utm_campaign=the_rail) on the explorer, then call `totalSupply()` and `canReceive(address)` on `https://mainnet-rpc.rayls.com` (chain ID 72957, [Rayls docs](https://docs.rayls.com/docs/public-chain-reference?utm_source=medium&utm_medium=community&utm_campaign=the_rail)).

The SHA-256 hashes of this run's five raw files:

```
b6d624b8fbcd3d18bdf4fae6165edd0005ef32e1d3a7d75d5c88e346fb5f251a  raw/bench.json
457a2265ad296da5429d8d55b4bafc0c0afd78facf2629deda8b107ceeeeef74  raw/checks.json
a84399fabd1452a7559d7c5b2f14266a83be98e95a5fbbdf443e3eb252b4f2bb  raw/evm_tokens.json
55089dad2dfc4483b54441de85230fed30643482ebec97699ccc7501b6ec12f4  raw/solana_buidl.json
e5a4fc022a8ada6a872f9d3a9c0c76612ee4bf17c0707b9496641efc247c75b8  raw/stellar_benji.json
```

## What are the limits of this test?

It shows what each contract, mint, or issuer account enforces at one pinned block or slot. It isn't legal advice, and it doesn't replace a review of the offering documents.

- `eth_call` simulates a transfer without sending it. A rule can change if an issuer attaches a module, changes roles or upgrades a proxy.
- Canton was covered from primary docs and Broadridge's published figures, not by the script (Canton's public explorer sits behind a Cloudflare challenge).
- Rayls Private Networks, Sovereign chains, and Enygma are described from Rayls documentation, not tested by the script.
- PASS only means a check ran and recorded the on-chain state. It is not a compliance grade.
- RWAWeekly and the Rayls Transparency Portal measure differently, so I kept them as separate sources.
- Each rerun uses a new random wallet and the latest blocks/slots, so supplies and fees will move.

## Sources

1. RWAWeekly, Tokenized RWAs by blockchain: https://rwaweekly.io/chains/
2. RWAWeekly, Which blockchain holds the most tokenised RWAs: https://rwaweekly.io/compare/tokenised-rwas-by-blockchain/
3. Memeburn, BlackRock's first blockchain report: https://memeburn.com/blackrocks-first-blockchain-report-ranks-7-networks/
4. Rayls Transparency Portal: https://dapp.rayls.com/transparency?utm_source=medium&utm_medium=community&utm_campaign=the_rail
5. Rayls blog, TokenOne on the Rayls Public Chain: https://www.rayls.com/blog/tokenone-tokenised-brazilian-credit-rayls-public-chain?utm_source=medium&utm_medium=community&utm_campaign=the_rail
6. Rayls blog, Public Chain mainnet launch on 30 April 2026: https://www.rayls.com/blog/rayls-public-chain-mainnet-launches?utm_source=medium&utm_medium=community&utm_campaign=the_rail
7. Rayls on X, Capitare announcement (Dec 15, 2026): https://x.com/RaylsLabs/status/2132875148672065955
8. Rayls blog, Núclea AMA recap: https://www.rayls.com/blog/nuclea-rayls-ama-recap?utm_source=medium&utm_medium=community&utm_campaign=the_rail
9. Rayls docs, Rayls Private Networks: https://docs.rayls.com/docs/rayls-private-networks?utm_source=medium&utm_medium=community&utm_campaign=the_rail
10. Rayls docs, Public Chain Tokenomics (USDr): https://docs.rayls.com/docs/public-chain-tokenomics?utm_source=medium&utm_medium=community&utm_campaign=the_rail
11. Rayls docs, Build for the Rayls Public Chain (chain ID 72957): https://docs.rayls.com/docs/public-chain-reference?utm_source=medium&utm_medium=community&utm_campaign=the_rail
12. Rayls explorer, NF01: https://explorer.rayls.com/token/0x36f480c489F4cF6AAcF91C7605504a840060e376?utm_source=medium&utm_medium=community&utm_campaign=the_rail
13. Rayls explorer, NF02: https://explorer.rayls.com/token/0x424CdECec00bfe64be85F2d53A3e49Ee28d05F05?utm_source=medium&utm_medium=community&utm_campaign=the_rail
14. Rayls explorer, NF03: https://explorer.rayls.com/token/0x6A05c0A11AAe5366F0A2520695b516ff6372f26c?utm_source=medium&utm_medium=community&utm_campaign=the_rail
15. BlackRock, official token addresses: https://www.blackrock.com/corporate/compliance/scams-and-fraud/blackrock-token-addresses
16. Etherscan, BUIDL on Ethereum: https://etherscan.io/token/0x7712c34205737192402172409a8F7ccef8aA2AEc
17. Snowtrace, BUIDL on Avalanche: https://snowtrace.io/token/0x53FC82f14F009009b440a706e31c9021E1196A2F
18. Etherscan, OUSG: https://etherscan.io/token/0x1B19C19393e2d034D8Ff31ff34c81252FcBbee92
19. Ondo docs, smart contract addresses: https://docs.ondo.finance/addresses
20. Stellar Horizon, BENJI issuer account: https://horizon.stellar.org/accounts/GBHNGLLIE3KWGKCHIKMHJ5HVZHYIK7WTBE4QF5PLAKL4CJGSEU7HZIW5
21. Solscan, BlackRock BUIDL on Solana (Token-2022): https://solscan.io/token/GyWgeqpy5GueU2YbkE8xqUeVEokCMMCEeUrfbtMw6phr
22. Solana docs, Token-2022 Extensions: https://solana.com/docs/tokens/extensions
23. Circle, USDC smart contract for BUIDL investors: https://www.circle.com/pressroom/circle-announces-usdc-smart-contract-for-transfers-by-blackrocks-buidl-fund-investors
24. EIB, first digital bond on a public blockchain: https://www.eib.org/en/press/all/2021-141-european-investment-bank-eib-issues-its-first-ever-digital-bond-on-a-public-blockchain
25. Alea Research, Benji on Stellar: https://alearesearch.io/newsletters/benji-first-tokenized-treasuries
26. Broadridge, Distributed Ledger Repo November 2026 volume: https://www.prnewswire.com/news-releases/broadridges-distributed-ledger-repo-reaches-record-397-billion-in-average-daily-volume-in-november-302956413.html
27. Canton docs, Privacy model: https://docs.canton.network/overview/learn/privacy-model
28. Avalanche docs, Snowman consensus: https://build.avax.network/docs/primary-network/avalanche-consensus
29. Chainlink data feeds: https://data.chain.link/
30. Verifier repo: https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026
