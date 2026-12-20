# What is the best blockchain for RWA tokenization in 2026?

No single chain is best for every RWA issuer. I tested eight live RWA token deployments on five chains on December 19, 2026, added a live BlackRock BUIDL check on Arbitrum One on December 20, 2026, and which chain fits depends on the issuer. Ethereum holds the most tokenized RWA value ($10.90B of $22.38B on RWAWeekly's chain ranking, as of December 17, 2026). Rayls Public Chain's public RPC reported 1.29s to finality, with zero finalized-head lag in my test. This is an RPC measurement, not a direct comparison with Avalanche's consensus-finality figure.

Per docs.rayls.com, Rayls Private Networks are for banks that need private balances.

![What is the best blockchain for RWA tokenization in 2026? The Compliance Officer's RWA Test, 68 of 68 checks ran](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/cover-medium.png?v=e76f089)

As of December 19, 2026, I ran the Compliance Officer's RWA Test (`verify.py`, [GitHub repo](https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026)). It asks the same read-only compliance and privacy questions of eight live RWA token deployments. Those deployments sit on five chains across three execution environments: EVM (Ethereum, Avalanche and Rayls), Stellar native assets/Soroban (Stellar), and Solana SVM (Solana). On December 20, 2026, a supplemental read-only check added BlackRock BUIDL on Arbitrum One, bringing the live coverage to six chains, still across three execution environments. Canton and ZKsync Prividium are included as documentation-based comparisons, not as chains tested by my script. All 68 checks ran, and every raw output is SHA-256 hashed so anyone can rerun it with a few commands.

A PASS here means the live read-only check ran and recorded the on-chain state. It is not a compliance grade for any token or chain. NF01 is TokenOne's debenture on Rayls Public Chain, and NF02 and NF03 are TokenOne's other two debentures there.

Key takeaways

- Ethereum holds $10.90B of the $22.38B on RWAWeekly's chain ranking (December 17, 2026), about 49% ([RWAWeekly](https://rwaweekly.io/compare/tokenised-rwas-by-blockchain/)).
- Transfer gates work three ways: a contract check (NF01, BUIDL on Ethereum, Avalanche and Arbitrum, OUSG), an issuer flag (BENJI), or a token extension (BUIDL on Solana).
- NF01 (a TokenOne debenture on Rayls Public Chain), BUIDL (Ethereum, Avalanche and Arbitrum), and OUSG reject a brand-new wallet in live `eth_call` simulations.
- BENJI enforces `auth_required` on Stellar, and BUIDL on Solana uses Token-2022's `transferHook` and `permanentDelegate`.
- None of the six live public chains hides holder balances from a public RPC read. Rayls offers Private Networks for that ([docs.rayls.com](https://docs.rayls.com/docs/rayls-private-networks)). One large holder per token is shown in Table 2.
- An NF01 transfer on Rayls cost $0.0030 in USDr dollar-priced gas.

## Which blockchains hold the most tokenized RWAs in 2026?

Ethereum leads. Stellar is second.

As of December 17, 2026, RWAWeekly's chain ranking tracks 17 chains with at least $1M in tokenized RWAs: Ethereum $10.90B, Stellar $4.21B, BNB Chain $3.41B, Solana $1.80B, Arbitrum $877.8M and Avalanche $588.4M ([RWAWeekly chains](https://rwaweekly.io/chains/)). BlackRock's first blockchain report, released December 2, 2026, puts Ethereum at about 51% of tokenized real-world assets ([Memeburn on the BlackRock report](https://memeburn.com/blackrocks-first-blockchain-report-ranks-7-networks/)). RWAWeekly's roughly 49% (December 17, 2026) and BlackRock's roughly 51% (December 2, 2026) come from different dates and methods, and I did not reconcile them.

Rayls Public Chain went live April 30, 2026 ([Rayls blog, mainnet launch](https://www.rayls.com/blog/rayls-public-chain-mainnet-launches)). Its Transparency Portal shows $6.1M of tokenized RWAs (as of December 17, 2026), including TokenOne's three debentures (R$35M at issue, assuming 1 token = R$1) ([Rayls Transparency Portal](https://dapp.rayls.com/transparency), [Rayls blog, TokenOne](https://www.rayls.com/blog/tokenone-tokenised-brazilian-credit-rayls-public-chain)).

Rayls' $6.1M is from its own Transparency Portal, as of December 17, 2026. RWAWeekly's ranking does not include Rayls yet.

![Where tokenized RWAs live today: RWAWeekly top 8 chains, plus the Rayls Transparency Portal as a separate source](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/chart-rwa-market.png?v=e76f089)

**Table 1. RWA market and where the cash leg settles (RWAWeekly figures as of December 17, 2026)**

| Chain | Tokenized RWA value (source) | Real deployments | Where the cash leg settles |
| --- | --- | --- | --- |
| Ethereum | $10.90B (RWAWeekly) | BlackRock BUIDL, Ondo OUSG, EIB EUR 100m digital bond (2021) | Stablecoins. Circle's smart contract lets BUIDL holders swap shares for USDC, 24/7. The EIB bond was selected by Banque de France for its CBDC experiments |
| Stellar | $4.21B (RWAWeekly) | Franklin Templeton BENJI | Off-chain, through the fund. BENJI shares live on Stellar, and redemptions wait for a business day (Alea) |
| Solana | $1.80B (RWAWeekly) | BlackRock BUIDL (365.86M tokens live on Token-2022 in my test) | Not checked |
| Avalanche | $588.4M (RWAWeekly) | BlackRock BUIDL (319.50M tokens on-chain in my test) | Not checked (Circle source covers Ethereum only) |
| Canton | Not on RWAWeekly's chain ranking | Broadridge Distributed Ledger Repo: $397B average daily repo volume in November 2026, $7.7T settled that month | Bank-to-bank repo and collateral between permissioned participants |
| Rayls | $6.1M (Rayls Transparency Portal, as of December 17, 2026) | TokenOne debentures (R$35M), Capitare receivables (announced Dec 15, 2026), Núclea (close to R$1B on a Rayls Private Network, as of the December 11, 2025 AMA recap) | Check docs.rayls.com for the Public Chain cash leg; USDr is used for gas. The Rayls Private Networks docs describe Enygma DvP, which swaps Enygma tokens for ERC-721 or ERC-1155 tokens in one settlement on the Private Network Hub (Enygma Public is a testnet pilot, as of December 19, 2026, per docs.rayls.com) |

Sources: [RWAWeekly](https://rwaweekly.io/chains/), [Circle](https://www.circle.com/pressroom/circle-announces-usdc-smart-contract-for-transfers-by-blackrocks-buidl-fund-investors), [EIB](https://www.eib.org/en/press/all/2021-141-european-investment-bank-eib-issues-its-first-ever-digital-bond-on-a-public-blockchain), [Alea](https://alearesearch.io/newsletters/benji-first-tokenized-treasuries), [Broadridge](https://www.prnewswire.com/news-releases/broadridges-distributed-ledger-repo-reaches-record-397-billion-in-average-daily-volume-in-november-302956413.html), [Rayls docs](https://docs.rayls.com/docs/rayls-private-networks), [Núclea AMA recap](https://www.rayls.com/blog/nuclea-rayls-ama-recap).

## What does a compliance officer check on an RWA token?

Six questions: is the supply real, can a stranger receive the token (who may transact), can the issuer freeze it, can the issuer move or claw it back, can the issuer pause it, and can a stranger read holder balances (who may read). I also check whether the contract is upgradeable and what kind of key controls it.

The Compliance Officer's RWA Test asks every token the same questions, live across EVM, Stellar, and Solana:

1. Supply. Read `totalSupply` at the address the issuer publishes, and reconcile it with the issuer's own figure where one exists.
2. Who may transact (receive gate). On EVM, simulate a real `transfer` with `eth_call` from a live holder to a brand-new random wallet, record the exact revert, and run a passing control to an approved wallet. On Stellar, check `auth_required`. On Solana, check the Token-2022 `transferHook` extension.
3. Freeze. Check the freeze function in deployed bytecode (`setFrozenTokens`, lock manager), Stellar `auth_revocable`, or Solana `freezeAuthority`.
4. Forced transfer or recovery. Check `forcedTransfer`, `seize`, admin burn, Stellar `auth_clawback_enabled`, or Solana Token-2022 `permanentDelegate` ([Solana docs](https://solana.com/docs/tokens/extensions)).
5. Pause, cost and finality. Read the pause flag, and measure block/slot time, gap to the finalized head, and USD cost of a transfer on each chain.
6. Who may read (public balance visibility). Issue an unauthenticated read-only RPC / Horizon call with zero API keys or credentials to prove whether any competitor can read exact holder balances.

`verify.py` makes no transactions and uses no keys. Every EVM call is pinned to one block per chain.

The committed run (December 19, 2026, 06:25 UTC) is pinned to Rayls block 16,762,125, Ethereum block 26,662,598 and Avalanche block 103,523,006. On Solana, the BUIDL mint was read at slot 483,301,563, and the slot-time benchmark used processed slot 483,301,299. On Stellar, the benchmark used ledger 66,074,024. These values are in [`raw/bench.json`](https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026/blob/2ce0aa81637399ff1b3d152974934e160731c5bc/raw/bench.json), [`raw/evm_tokens.json`](https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026/blob/2ce0aa81637399ff1b3d152974934e160731c5bc/raw/evm_tokens.json) and [`raw/solana_buidl.json`](https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026/blob/2ce0aa81637399ff1b3d152974934e160731c5bc/raw/solana_buidl.json).

## Which compliance controls do live RWA tokens enforce?

![The Compliance Officer's RWA Test scorecard: 68 of 68 checks ran on the December 19 committed run, plus supplemental checks on BUIDL on Arbitrum One (6th live chain), Ondo USDY and the TokenOne vault; 6 live chains and 3 VMs](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/scorecard.png?v=e76f089)

The live-tested primary RWA token on each of the five public chains gates who may transact. None of the five hides holder balances from a public RPC read.

**Table 2. Live compliance and privacy scorecard (December 19, 2026, 06:25 UTC, 68 of 68 checks ran)**

| Token (chain) | Live supply | Who may transact? (fresh wallet) | Passing control | Freeze | Forced move | Code / admin key | Who may read? (unauthenticated public RPC) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| NF01 (Rayls) | 10,000,000 | Reverts: `CannotTransfer` | OK, 61,788 gas | `setFrozenTokens` | `forcedTransfer` | Not upgradeable (role holders for `setFrozenTokens` and `forcedTransfer` not checked here) | Public read: 10,000,000 NF01 in one wallet (holder identity not verified) |
| BUIDL (Ethereum) | 160,568,860.08 | Reverts: "Wallet not in registry service" | OK, 1,719,524 gas | Investor lock | `seize` | Upgradeable proxy | Public read: 55,269,639.12 BUIDL |
| BUIDL (Avalanche) | 319,504,867.48 | Reverts: "Wallet not in registry service" | OK, 625,180 gas | Investor lock | `seize` | Upgradeable proxy | Public read: 272,014,216.25 BUIDL |
| BUIDL (Solana) | 365,859,989.80 | Token-2022 `transferHook` (full address in Findings below) | Protocol-level hook | `freezeAuthority` | `permanentDelegate` | Token-2022 mint; PDA authority + transfer hook (full addresses below & in `raw/solana_buidl.json`) | Public read: 133,027,426.06 BUIDL |
| OUSG (Ethereum) | 1,089,154.83 | Reverts: "`to` address must be KYC'd to receive tokens" | OK, 79,823 gas | Via KYC registry, not on token | Admin burn only | EIP-1967 proxy; admin is a contract | Public read: 336,339.56 OUSG |
| BENJI (Stellar) | 1,030,029,236.56 authorized | `auth_required`: 1,413 authorized, 1,191 unauthorized | n/a | `auth_revocable` | `auth_clawback_enabled` | Issuer account with 15 signers, high threshold 6 | Public read: 310,269,213.22 BENJI |

NF01 is the primary Rayls token shown in the scorecard; TokenOne's other two debentures (NF02 and NF03) are covered in the supply findings.

Ondo uses two different gates on Ethereum. In my supplemental run at Ethereum block 26,664,908 (December 19, 2026, 14:08 UTC), OUSG's sibling USDY ([Ondo docs](https://docs.ondo.finance/addresses)) returned `isAllowed = true` for a brand-new wallet, with `isBlocked` and `isSanctioned` both false, and a simulated transfer from a holder to that wallet went through. OUSG, by contrast, rejected a brand-new wallet because the `to` address must be KYC'd.

Arbitrum One is the sixth live chain. In a supplemental run at Arbitrum block 534,994,729 (December 20, 2026, 06:45 UTC), BlackRock BUIDL on Arbitrum ([`0xA6525Ae43eDCd03dC08E775774dCAbd3bb925872`](https://arbiscan.io/token/0xA6525Ae43eDCd03dC08E775774dCAbd3bb925872), from [BlackRock's official list](https://www.blackrock.com/corporate/compliance/scams-and-fraud/blackrock-token-addresses)) had a `totalSupply` of 12,677,029.38 BUIDL. A simulated transfer from a holder to a brand-new wallet (`0xf695884c1f5da84b542cf6907cb5989c2b4617b3`, nonce 0) reverted with "Wallet not in registry service", the same gate as BUIDL on Ethereum and Avalanche, while the passing control from that holder to a registered wallet succeeded. The control transfer was estimated at 1,692,573 gas; at the RPC gas price of 0.020032 gwei and Chainlink ETH/USD $1,548.90, that is about $0.0525, and a basic 21,000-gas transfer about $0.000652. An unauthenticated `balanceOf` read one holder's balance of 12,673,084.01 BUIDL, so holder balances on Arbitrum One are publicly readable, as on Ethereum ([supplemental checks](https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026/blob/main/raw/supplemental_checks.json)).

Contracts: [NF01](https://explorer.rayls.com/token/0x36f480c489F4cF6AAcF91C7605504a840060e376), [NF02](https://explorer.rayls.com/token/0x424CdECec00bfe64be85F2d53A3e49Ee28d05F05), [NF03](https://explorer.rayls.com/token/0x6A05c0A11AAe5366F0A2520695b516ff6372f26c), [BUIDL Ethereum](https://etherscan.io/token/0x7712c34205737192402172409a8F7ccef8aA2AEc), [BUIDL Avalanche](https://snowtrace.io/token/0x53FC82f14F009009b440a706e31c9021E1196A2F), [BUIDL Solana](https://solscan.io/token/GyWgeqpy5GueU2YbkE8xqUeVEokCMMCEeUrfbtMw6phr), [OUSG](https://etherscan.io/token/0x1B19C19393e2d034D8Ff31ff34c81252FcBbee92), [BENJI issuer](https://horizon.stellar.org/accounts/GBHNGLLIE3KWGKCHIKMHJ5HVZHYIK7WTBE4QF5PLAKL4CJGSEU7HZIW5). Holder balances were read from one large holder per token; the exact holder addresses are in [`raw/evm_tokens.json`](https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026/blob/2ce0aa81637399ff1b3d152974934e160731c5bc/raw/evm_tokens.json), [`raw/solana_buidl.json`](https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026/blob/2ce0aa81637399ff1b3d152974934e160731c5bc/raw/solana_buidl.json) and [`raw/stellar_benji.json`](https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026/blob/2ce0aa81637399ff1b3d152974934e160731c5bc/raw/stellar_benji.json), and can be reproduced with `verify.py`. Solana BUIDL's authority accounts are in [`raw/solana_buidl.json`](https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026/blob/2ce0aa81637399ff1b3d152974934e160731c5bc/raw/solana_buidl.json). Addresses match [BlackRock's official list](https://www.blackrock.com/corporate/compliance/scams-and-fraud/blackrock-token-addresses) and [Ondo's docs](https://docs.ondo.finance/addresses).

Findings:

- TokenOne's supply reconciles exactly. NF01, NF02 and NF03 add up to 35,000,000, matching the R$35M Rayls published for the three debentures, assuming 1 token = R$1.
- Alongside the NF01, NF02 and NF03 debentures, the TokenOne pilot vault on Rayls Public Chain issues its own share token, RLSTKONE02. In one `claimSharesOnBehalf` transaction at Rayls block 14,870,020 (November 20, 2026, 15:12 UTC), the calldata listed three addresses, and the vault sent RLSTKONE02 shares to each of them in Transfer logs 1, 3 and 5, each matched by the Deposit log right after it ([supplemental checks](https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026/blob/main/raw/supplemental_checks.json)).
- On NF01 the rule lives in the token's compliance module. NF01's `ComplianceModuleV2` is verified, with KYC, allowlist and attestation functions. A brand-new wallet gets `canReceive = false`, and the transfer reverts with `CannotTransfer`, while the passing control to an approved wallet succeeds.
- On Solana, BUIDL's controls sit under a program-owned PDA. BUIDL on Solana (`GyWgeqpy5GueU2YbkE8xqUeVEokCMMCEeUrfbtMw6phr`, 365.86M supply) runs on `spl-token-2022`. Its `transferHook` program is `FsE8mCJyvgMzqJbfHbJQm3iuf3cRZC6n2vZi1Q8rQCy2`. Its mint, freeze and permanent delegate authority is the PDA `APm3MWbXfMMKAWgsDVnxcAGbLjvRxubPu1A8a5SA2kbJ`, an account owned by program `7tXjmbkZVY3Gmg9kDBebcNXT1yC5pyoxxXVLwdbv9tvP` rather than a plain keypair ([`raw/solana_buidl.json`](https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026/blob/2ce0aa81637399ff1b3d152974934e160731c5bc/raw/solana_buidl.json)).
- The token contracts on Rayls are not upgradeable proxies (the EIP-1967 implementation slot is empty). Their `setFrozenTokens` and `forcedTransfer` functions are the same class of regulated-asset controls that BUIDL, BENJI and OUSG have (investor lock and `seize`, Stellar `auth_revocable` and `auth_clawback_enabled`, and admin burn). BUIDL and OUSG use upgradeable proxies (allowing contract logic updates), while NF01 is not a proxy (role holders not checked here).
- BENJI gates transfers at the account level. Stellar's issuer flags make every holder need authorization, let the issuer freeze a holder, and let it claw back, controlled by a 15-signer multisig (high threshold 6) on the [BENJI issuer account](https://horizon.stellar.org/accounts/GBHNGLLIE3KWGKCHIKMHJ5HVZHYIK7WTBE4QF5PLAKL4CJGSEU7HZIW5).
- Gas for the passing transfer in this test: BUIDL needed 1,719,524 gas on Ethereum ($0.1870) and 625,180 gas on Avalanche ($0.0288). The NF01 transfer on Rayls needed 61,788 gas ($0.0030).

![Real terminal: python3 show_proof.py and sha256sum -c, 68 of 68 read-only checks ran and 6 of 6 SHA-256 hashes OK](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/terminal-pass.png?v=e76f089)

![Real terminal: python3 verify_supplemental.py, 6 of 6 SHA-256 hashes and all supplemental checks for Ondo USDY, the TokenOne vault and BUIDL on Arbitrum One passed](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/terminal-proof-hashes.png?v=e76f089)

Narrated walkthrough on YouTube: [watch the live run](https://youtu.be/vKROCpZUgUQ)

<https://youtu.be/vKROCpZUgUQ>

## How do Ethereum, Avalanche, Stellar, Solana and Rayls compare on finality and transfer cost?

I measured each figure live through public RPC on December 19, 2026. On Ethereum, Avalanche and Rayls, time to finality is the average block time plus the gap between the latest block and the block the RPC marks `finalized`. On Solana, it is the average slot time plus the gap between the processed slot and the finalized slot. On Stellar, a closed ledger is final, so the figure is the ledger close time.

On Rayls the finalized block was the latest block (0s lag). With 1.29s blocks, that is the shortest time to finality of the five chains, as reported by the public RPC. Solana followed at 2.17s, Stellar closed a final ledger every 5.00s, Avalanche's public RPC finalized head trailed by 5 blocks (8.00s total), and Ethereum's finalized head trailed the latest block by 16 minutes. A basic transfer costs under a cent on all five chains. The BUIDL transfer on Ethereum cost $0.1870.

Measured live on December 19, 2026:

- Rayls: Gas is paid in USDr. Per docs.rayls.com, as of December 19, 2026, $USDr is the native gas token of the Rayls Public Chain, and is pegged 1:1 to the US dollar and backed by USDC bridged from Ethereum, so that every $USDr in circulation has a corresponding $USDC.e (the bridged form of Ethereum USDC) locked in an onchain escrow ([Rayls docs, Public Chain Tokenomics](https://docs.rayls.com/docs/public-chain-tokenomics)). A basic transfer cost $0.0010 and the NF01 transfer $0.0030. The Rayls Transparency Portal shows an average transaction cost of $0.0029 ([Rayls Transparency Portal](https://dapp.rayls.com/transparency)).
- Solana: 0.217-second slots, with the finalized head 9 slots (1.95s) behind processed, 2.17s total to finality. Base 1-signature fee (5,000 lamports) cost $0.0003 using Chainlink's on-chain SOL/USD feed `0x4ffC43a60e009B551865A93d232E33Fce9f01507` on Ethereum ($59.86, read during the committed run, which finished at 06:25:55 UTC on December 19, 2026, [Chainlink data feeds](https://data.chain.link/)).
- Stellar: 5.00-second ledgers, final on close under the Stellar Consensus Protocol. Median fee was 100 stroops, about $0.0000012 at the Stellar DEX XLM/USDC order book mid (Circle USDC issuer), 0.1209 USDC per XLM, read during the same run.
- Avalanche: 1.00-second average block time over the last 100 blocks. At the pinned latest block 103,523,006 (06:24:41 UTC), the public RPC's `finalized` head was block 103,523,001 (06:24:34 UTC), 5 blocks back but 7 seconds earlier by block timestamp, because those 5 blocks averaged 1.4s each rather than the 1.00s average. Adding the 1.00s average block time gives 8.00s total.
- Avalanche RPC lag: that 8.00s is the finalized-head lag the public RPC showed at the pinned block. Avalanche's own docs describe Snowman consensus as giving sub-second, immutable finality, with about 1 second acceptance latency, so read 8.00s as an RPC lag, not as Avalanche's consensus finality ([Avalanche docs](https://build.avax.network/docs/primary-network/avalanche-consensus)). A basic transfer cost $0.0010 and the BUIDL transfer $0.0288.
- Ethereum: 12.00-second blocks, with the finalized head 81 blocks behind (972s lag, 984s total, about 16 minutes). A basic transfer cost $0.0023, OUSG $0.0087, and BUIDL $0.1870.

USD conversion rates for the committed run, all recorded in [`raw/bench.json`](https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026/blob/2ce0aa81637399ff1b3d152974934e160731c5bc/raw/bench.json): ETH/USD $1,561.08 from Chainlink's on-chain feed `0x5f4eC3Df9cbd43714FE2740f5E3616155c5b8419` on Ethereum; AVAX/USD $6.147 from Chainlink's on-chain feed `0xFF3EEb22B5E3dE6e705b44749C2559d704923FD7` on Ethereum; SOL/USD $59.86 from the Chainlink feed above; XLM/USDC 0.1209 from the Stellar DEX order book mid; and USDr at $1, since gas on Rayls is paid in USDr. The Chainlink feeds and the Stellar order book were read during the run, which finished at 06:25:55 UTC on December 19, 2026.

![Time to finality and USD cost per transfer across Rayls, Solana, Stellar, Avalanche and Ethereum](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/chart-fee-finality.png?v=e76f089)

## Can anyone read holder balances on a public RPC, and how do Canton, ZKsync Prividium and Rayls handle it?

Yes, on all six live public chains with zero credentials. On these chains the issuer decides who may transact. Nobody decides who may read. None of them hides balances from a public RPC read: `verify.py` read one large holder balance on every one of the five chains in the committed run (Table 2), and the supplemental check read one on Arbitrum One.

Rayls separates two layers. The Public Chain is open to read. Rayls Private Networks keep internal bank activity on each institution's Sovereign chain. The network operator can read cross-chain transactions through the Auditor Explorer (per docs.rayls.com).

For open funds or transparent public credit, public readability is fine. A bank may not want client positions readable on a public RPC. For private balances, banks can compare these privacy models:

- Canton uses sub-transaction privacy: each participant sees only the parts of a transaction they are party to ([Canton privacy docs](https://docs.canton.network/overview/learn/privacy-model)). Broadridge's Distributed Ledger Repo on Canton averaged $397B a day in November 2026 ($7.7T settled that month, [Broadridge](https://www.prnewswire.com/news-releases/broadridges-distributed-ledger-repo-reaches-record-397-billion-in-average-daily-volume-in-november-302956413.html)).
- ZKsync Prividium (docs only) is a permissioned private chain for institutions, built on ZKsync. Per the Prividium docs, transaction contents, contract code, storage and balances stay on the chain's own infrastructure, and the Prividium API authorizes every JSON-RPC request and filters each response to the caller's permissions. A Prividium Ledger chain posts a batch commitment and a ZK proof to an L1 such as Ethereum, which show the batch number, the new state root and when the batch settled, not the transactions in it ([Prividium docs, architecture](https://docs.zksync.io/zk-stack/prividium/overview), [data published to L1](https://docs.prividium.com/getting-started/introduction/data-on-l1)). Unlike Canton, it is EVM-based; like Rayls Private Networks, it keeps ledger data inside operator-controlled infrastructure, while Rayls pairs that private layer with a public EVM chain.
- Rayls pairs a public EVM chain with Rayls Private Networks. Each institution runs its own Sovereign chain, so client balances stay local. Cross-bank delivery-versus-payment settles through the Private Network Hub using Enygma. Other members cannot see the private transfer amounts and receivers. The network operator can read cross-chain activity through the Auditor Explorer (per docs.rayls.com). The Auditor Explorer is a web interface for searching decrypted cross-chain transactions ([Rayls Private Networks docs](https://docs.rayls.com/docs/rayls-private-networks)). Enygma Public, the public-chain version, is a testnet pilot (as of December 19, 2026, per docs.rayls.com).

![Capitare receivables deal flow on Rayls and who sees what across Public Chain, Sovereign chain, Hub and Auditor Explorer](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/deal-flow.png?v=e76f089)

Núclea has tokenized close to R$1B of Brazilian receivables on a Rayls Private Network (as of the December 11, 2025 AMA recap), in production since June 2024 ([Núclea AMA recap](https://www.rayls.com/blog/nuclea-rayls-ama-recap)), and on December 15, 2026 Rayls announced Capitare's WhatsApp-to-onchain invoice-advance workflow ([Rayls on X](https://x.com/RaylsLabs/status/2132875148672065955)).

## Which chain fits each issuer?

**Table 3. Compliance officer's decision matrix**

| If you need | Best fit | Evidence from this test and primary sources |
| --- | --- | --- |
| The most tokenized RWA value and DeFi reach | Ethereum | $10.90B of tokenized RWAs; BUIDL and OUSG gates enforced; 24/7 USDC swap route for BUIDL (trade-off: 984-second RPC-based time-to-finality estimate, public balances) |
| Fund shares across many retail/institutional wallets with account-level issuer flags | Stellar | BENJI issuer: `auth_required`, `auth_revocable`, `auth_clawback_enabled` under 15-signer multisig; 5.0s final ledgers; $0.0000012 fee (trade-off: public balances) |
| High-throughput non-EVM settlement with protocol-level token extensions | Solana | BUIDL-SOL (365.86M supply) uses Token-2022 `transferHook`, `freezeAuthority`, `permanentDelegate` under a program-owned PDA; 2.17s finality; $0.0003 fee (trade-off: public balances) |
| Fast EVM transfers with BUIDL's registry gate | Avalanche | BUIDL live (319.50M supply) with the same registry gate; 7.0s finalized-head lag; 8.0s total (public RPC); $0.0288 compliant transfer (trade-off: AVAX gas, public balances) |
| Bank-to-bank repo and collateral with sub-transaction privacy | Canton | $397B average daily repo on Broadridge DLR in November 2026; per-party encrypted views (trade-off: non-EVM, permissioned network) |
| EVM compatibility, 1.29s RPC-reported finality in my Rayls test, dollar-priced gas, and private ledgers for banks (docs). | Rayls | RPC-reported finality (1.29s, 0s finalized-head lag); $0.0010–$0.0030 USDr gas; NF01 `CannotTransfer`, `setFrozenTokens`, `forcedTransfer`; Private ledger per bank (docs); Enygma DvP (docs; Enygma Public is a testnet pilot as of December 19, 2026); Núclea (close to R$1B, as of the December 11, 2025 AMA recap) is a Rayls production deployment; Capitare's receivables workflow was announced December 15, 2026 |

**Table 4. Does Rayls meet all four requirements? Split by what was tested live and what comes from docs**

| Requirement | Ethereum | Avalanche | Stellar | Solana | Canton (docs only) | Rayls Public Chain (tested live) | Rayls Private Networks (docs only) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Sub-2s finality | No (972s lag, 984s total) | Not shown by RPC lag (7.0s finalized-head lag; 8.0s total; docs say sub-second consensus finality) | No (5.0s) | Close (2.17s) | From docs, not tested | 0s RPC finalized-head lag (measured, 1.29s) | From docs, not tested |
| EVM smart-contract compatibility | Yes | Yes | No | No | No | Yes | From docs, not tested |
| Dollar-priced gas (USDr, $0.0010–$0.0030 at test time) | No (ETH) | No (AVAX) | No (XLM) | No (SOL) | Fee model: from docs, not tested | Yes (USDr, pegged 1:1 to USD) | From docs, not tested |
| Confidential balances | No (public) | No (public) | No (public) | No (public) | Yes (from docs, not tested) | Public (open to read) | Internal activity on each bank's Sovereign chain; cross-chain traffic readable by the network operator via Auditor Explorer (docs) |

Rayls Public Chain met three of the four in live tests. The fourth, private balances, is covered by Rayls Private Networks (per docs.rayls.com, not tested).

## How can you check this yourself?

Run these commands. The script is standard-library Python, read-only, uses no API keys, and finishes in about a minute.

```
git clone https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026
cd rayls-w7-rwa-2026
python3 verify.py
python3 show_proof.py
sha256sum -c hashes.sha256
python3 verify_supplemental.py
```

For Rayls, you can also check by hand: open the [Rayls Transparency Portal](https://dapp.rayls.com/transparency), then the [NF01 token page](https://explorer.rayls.com/token/0x36f480c489F4cF6AAcF91C7605504a840060e376) on the explorer, then call `totalSupply()` and `canReceive(address)` on `https://mainnet-rpc.rayls.com` (chain ID 72957, [Rayls docs](https://docs.rayls.com/docs/public-chain-reference)).

The SHA-256 hashes of this run's five raw files, plus the supplemental checks file:

```
b6d624b8fbcd3d18bdf4fae6165edd0005ef32e1d3a7d75d5c88e346fb5f251a  raw/bench.json
457a2265ad296da5429d8d55b4bafc0c0afd78facf2629deda8b107ceeeeef74  raw/checks.json
a84399fabd1452a7559d7c5b2f14266a83be98e95a5fbbdf443e3eb252b4f2bb  raw/evm_tokens.json
55089dad2dfc4483b54441de85230fed30643482ebec97699ccc7501b6ec12f4  raw/solana_buidl.json
e5a4fc022a8ada6a872f9d3a9c0c76612ee4bf17c0707b9496641efc247c75b8  raw/stellar_benji.json
4c2dd9bf1ab8f4eb41a23109d35f0288cd8c3f78ed4a287e3af713517cb5a240  raw/supplemental_checks.json
```

## What are the limits of this test?

It shows what each contract, mint, or issuer account enforces at one pinned block or slot. This is not legal advice.

- `eth_call` simulates a transfer without sending it. A rule can change if an issuer attaches a module, changes roles or upgrades a proxy.
- Canton was covered from primary docs and Broadridge's published figures, and ZKsync Prividium from the Prividium docs, not by the script (Canton's public explorer sits behind a Cloudflare challenge).
- The Arbitrum One BUIDL check is a supplemental run on December 20, 2026, saved in `raw/supplemental_checks.json`; it is not part of the 68 checks of the December 19 committed run.
- Rayls Private Networks, Sovereign chains, and Enygma are described from Rayls documentation, not tested by the script.
- RWAWeekly and the Rayls Transparency Portal measure differently, so I kept them as separate sources.
- Each rerun uses a new random wallet and the latest blocks/slots, so supplies and fees will move.

## Sources (as of December 19, 2026)

1. RWAWeekly, Tokenized RWAs by blockchain: https://rwaweekly.io/chains/
2. RWAWeekly, Which blockchain holds the most tokenised RWAs: https://rwaweekly.io/compare/tokenised-rwas-by-blockchain/
3. Memeburn, BlackRock's first blockchain report: https://memeburn.com/blackrocks-first-blockchain-report-ranks-7-networks/
4. Rayls Transparency Portal: https://dapp.rayls.com/transparency
5. Rayls blog, TokenOne on the Rayls Public Chain: https://www.rayls.com/blog/tokenone-tokenised-brazilian-credit-rayls-public-chain
6. Rayls blog, Public Chain mainnet launch on 30 April 2026: https://www.rayls.com/blog/rayls-public-chain-mainnet-launches
7. Rayls on X, Capitare announcement (Dec 15, 2026): https://x.com/RaylsLabs/status/2132875148672065955
8. Rayls blog, Núclea AMA recap (December 11, 2025): https://www.rayls.com/blog/nuclea-rayls-ama-recap
9. Rayls docs, Rayls Private Networks: https://docs.rayls.com/docs/rayls-private-networks
10. Rayls docs, Public Chain Tokenomics (USDr): https://docs.rayls.com/docs/public-chain-tokenomics
11. Rayls docs, Build for the Rayls Public Chain (chain ID 72957): https://docs.rayls.com/docs/public-chain-reference
12. Rayls explorer, NF01: https://explorer.rayls.com/token/0x36f480c489F4cF6AAcF91C7605504a840060e376
13. Rayls explorer, NF02: https://explorer.rayls.com/token/0x424CdECec00bfe64be85F2d53A3e49Ee28d05F05
14. Rayls explorer, NF03: https://explorer.rayls.com/token/0x6A05c0A11AAe5366F0A2520695b516ff6372f26c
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
31. Etherscan, Ondo USDY on Ethereum: https://etherscan.io/token/0x96F6eF951840721AdBF46Ac996b59E0235CB985C
32. Rayls blog, What are crypto vaults? (TokenOne pilot vault): https://www.rayls.com/blog/what-are-crypto-vaults
33. Rayls explorer, TokenOne vault share token RLSTKONE02: https://explorer.rayls.com/token/0x1811630B90e6966573e809270a5e9316A25DE6fe
34. Rayls explorer, TokenOne vault claim transaction (logs): https://explorer.rayls.com/tx/0x2ca2145deff94ea870d73a994437f688a802983e395fa57a48abe6f7be0acf21?tab=logs
35. Arbiscan, BlackRock BUIDL on Arbitrum One: https://arbiscan.io/token/0xA6525Ae43eDCd03dC08E775774dCAbd3bb925872
36. ZKsync docs, Prividium architecture overview: https://docs.zksync.io/zk-stack/prividium/overview
37. Prividium docs, Data published to L1: https://docs.prividium.com/getting-started/introduction/data-on-l1
38. YouTube, narrated walkthrough: https://youtu.be/vKROCpZUgUQ
