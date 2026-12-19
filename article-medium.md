# What is the best blockchain for RWA tokenization in 2026?

There is no single best blockchain for RWA tokenization in 2026: the right chain depends on what the issuer needs most. Ethereum is the default for liquidity, Stellar for fund distribution, Solana for high-speed Token-2022 settlement, Canton for bank-to-bank repo privacy, and Rayls for regulated assets that need instant EVM finality, dollar-priced gas, contract-level compliance on a public chain, and a private ledger for each bank.

![What is the best blockchain for RWA tokenization in 2026? The Compliance Officer's RWA Test, 68 of 68 live checks](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/cover-medium.png)

As of December 19, 2026, I ran the same read-only compliance and privacy test across eight live RWA token deployments on five chains spanning three virtual-machine architectures (EVM: Ethereum, Avalanche, Rayls; Stellar; and Solana). All 68 checks passed, and every raw output is SHA-256 hashed so anyone can rerun it with one command.

**Key takeaways**

- Ethereum holds $10.90B of the $22.38B on the RWAWeekly board as of December 17, 2026, about half the market ([RWAWeekly](https://rwaweekly.io/compare/tokenised-rwas-by-blockchain/)).
- All four issuer families enforce transfer gates (who may transact): NF01, BUIDL (Ethereum and Avalanche), and OUSG reject a brand-new wallet in live `eth_call` simulations; BENJI enforces `auth_required` on Stellar; and BUIDL on Solana uses Token-2022's `transferHook` and `permanentDelegate`.
- **The live privacy test exposed the real gap (who may read):** unauthenticated public RPC reads revealed exact institutional positions on every public chain tested, from 10M NF01 on Rayls Public Chain and 55.3M–272.0M BUIDL on Ethereum/Avalanche, to 133.0M BUIDL on Solana and 310.3M BENJI on Stellar.
- On Rayls, the finalized block was the latest block (1.29s finality, 0s lag, fastest of all five chains tested), and an NF01 transfer cost $0.0030 in USDr dollar-priced gas.

## Which blockchains hold the most tokenized RWAs in 2026?

Ethereum leads by a wide margin, Stellar is second, and the rest of the market is spread across more than a dozen chains. Rayls launched its public chain on April 30, 2026, and reports live RWA figures on the Rayls Transparency Portal ($6.1M as of December 17, 2026).

As of December 17, 2026, the RWAWeekly board tracks 17 chains with at least $1M in tokenized RWAs: Ethereum $10.90B, Stellar $4.21B, BNB Chain $3.41B, Solana $1.80B, Arbitrum $877.8M and Avalanche $588.4M ([RWAWeekly chains](https://rwaweekly.io/chains/)). BlackRock's first blockchain report, released December 2, 2026, puts Ethereum at about 51% of tokenized real-world assets ([Memeburn on the BlackRock report](https://memeburn.com/blackrocks-first-blockchain-report-ranks-7-networks/)).

Rayls isn't on the RWAWeekly board yet (as of December 19, 2026). The Rayls Transparency Portal shows $6.1M in tokenized RWAs on the Rayls Public Chain, which has been live since 30 April 2026 ([Rayls Transparency Portal](https://dapp.rayls.com/transparency?utm_source=medium&utm_medium=community&utm_campaign=the_rail)). TokenOne's NF01, NF02 and NF03 debentures there are worth R$35M (about $6.3M) at issue ([Rayls blog](https://www.rayls.com/blog/tokenone-tokenised-brazilian-credit-rayls-public-chain?utm_source=medium&utm_medium=community&utm_campaign=the_rail)).

![Where tokenized RWAs live today: RWAWeekly top 8 chains, plus the Rayls Transparency Portal as a separate source](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/chart-rwa-market.png)

**Table 1. RWA market and where the cash leg settles (RWAWeekly figures as of December 17, 2026)**

| Chain | Tokenized RWA value (source) | Real deployments | Where the cash leg settles |
| --- | --- | --- | --- |
| Ethereum | $10.90B (RWAWeekly) | BlackRock BUIDL, Ondo OUSG, EIB EUR 100m digital bond (2021) | Stablecoins. Circle's smart contract lets BUIDL holders swap shares for USDC, 24/7. The EIB bond was selected by Banque de France for its CBDC experiments |
| Stellar | $4.21B (RWAWeekly) | Franklin Templeton BENJI | Off-chain, through the fund. BENJI shares live on Stellar, and redemptions wait for a business day (Alea) |
| Solana | $1.80B (RWAWeekly) | BlackRock BUIDL (365.86M tokens live on Token-2022 in my test) | USDC / stablecoins on Solana; Token-2022 transfer hooks gate secondary moves |
| Avalanche | $588.4M (RWAWeekly) | BlackRock BUIDL (319.50M tokens on-chain in my test) | Same as BUIDL on Ethereum |
| Canton | Not on the RWAWeekly board | Broadridge Distributed Ledger Repo: $397B average daily repo volume in November 2026, $7.7T settled that month | Bank-to-bank repo and collateral between permissioned participants |
| Rayls | $6.1M (Rayls Transparency Portal) | TokenOne debentures (R$35M), Capitare receivables (announced Dec 15, 2026), Núclea (close to R$1B on a Rayls Private Network) | USDr is the dollar gas token on the public chain. On Private Networks, Enygma DvP settles token swaps in one step on the Hub |

Sources: [RWAWeekly](https://rwaweekly.io/chains/), [Circle](https://www.circle.com/pressroom/circle-announces-usdc-smart-contract-for-transfers-by-blackrocks-buidl-fund-investors), [EIB](https://www.eib.org/en/press/all/2021-141-european-investment-bank-eib-issues-its-first-ever-digital-bond-on-a-public-blockchain), [Alea](https://alearesearch.io/newsletters/benji-first-tokenized-treasuries), [Broadridge](https://www.prnewswire.com/news-releases/broadridges-distributed-ledger-repo-reaches-record-397-billion-in-average-daily-volume-in-november-302956413.html), [Rayls docs](https://docs.rayls.com/docs/rayls-private-networks?utm_source=medium&utm_medium=community&utm_campaign=the_rail), [Núclea AMA recap](https://www.rayls.com/blog/nuclea-rayls-ama-recap?utm_source=medium&utm_medium=community&utm_campaign=the_rail).

## What does a compliance officer check on an RWA token?

Six questions: is the supply real, can a stranger receive the token (who may transact), can the issuer freeze it, can the issuer move or claw it back, can the issuer pause it, and can a stranger read institutional balances (who may read). I also check whether the contract is upgradeable and what kind of key controls it.

The Compliance Officer's RWA Test asks every token the same questions, live across EVM, Stellar, and Solana:

1. **Supply.** Read `totalSupply` at the address the issuer publishes, and reconcile it with the issuer's own figure where one exists.
2. **Who may transact (receive gate).** On EVM, simulate a real `transfer` with `eth_call` from a live holder to a brand-new random wallet, record the exact revert, and run a passing control to an approved wallet. On Stellar, check `auth_required`. On Solana, check the Token-2022 `transferHook` extension.
3. **Freeze.** Check the freeze function in deployed bytecode (`setFrozenTokens`, lock manager), Stellar `auth_revocable`, or Solana `freezeAuthority`.
4. **Forced transfer or recovery.** Check `forcedTransfer`, `seize`, admin burn, Stellar `auth_clawback_enabled`, or Solana Token-2022 `permanentDelegate`.
5. **Pause, cost and finality.** Read the pause flag, and measure block/slot time, gap to the finalized head, and USD cost of a transfer on each chain.
6. **Who may read (public balance visibility).** Issue an unauthenticated read-only RPC / Horizon call with zero API keys or credentials to prove whether any competitor can read exact institutional holder balances.

It makes no transactions and uses no keys. Every EVM call is pinned to one block per chain.

## What did the live test find?

All four issuer families enforce who may transact across all three VM architectures, yet every single public chain fails the who-may-read test for confidential positions.

![The Compliance Officer's RWA Test scorecard: 68 of 68 checks across 8 live token deployments on 5 chains and 3 VMs](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/scorecard.png)

**Table 2. Live compliance and privacy scorecard (December 19, 2026, 06:25 UTC, 68/68 checks PASS)**

| Token (chain) | Live supply | Who may transact? (fresh wallet) | Passing control | Freeze | Forced move | Code / admin key | Who may read? (unauthenticated public RPC) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| NF01 (Rayls) | 10,000,000 | Reverts: `CannotTransfer` | OK, 61,788 gas | `setFrozenTokens` | `forcedTransfer` | Not upgradeable; 4 roles on one EOA | EXPOSED: 10,000,000 NF01 (`0x9B170C46..`) |
| NF02 / NF03 (Rayls) | 20,000,000 / 5,000,000 | No compliance module attached (per-asset issuer setting) | OK, 37,214 gas | `setFrozenTokens` | `forcedTransfer` | Not upgradeable; same issuer EOA | EXPOSED: 20,000,000 NF02 / 5,000,000 NF03 |
| BUIDL (Ethereum) | 160,568,860.08 | Reverts: "Wallet not in registry service" | OK, 1,719,524 gas | Investor lock | `seize` | Upgradeable DS proxy; owner is an EOA | EXPOSED: 55,269,639.12 BUIDL (`0xed71aa0d..`) |
| BUIDL (Avalanche) | 319,504,867.48 | Reverts: "Wallet not in registry service" | OK, 625,180 gas | Investor lock | `seize` | ERC-1967 proxy; same owner EOA | EXPOSED: 272,014,216.25 BUIDL (`0x76a38a6a..`) |
| BUIDL (Solana) | 365,859,989.80 | Token-2022 `transferHook` (`FsE8mCJy..`) | Protocol-level hook | `freezeAuthority` | `permanentDelegate` | Token-2022 mint; authority is a program-owned PDA (`7tXjmbkZ..`) | EXPOSED: 133,027,426.06 BUIDL (`HYP6YSsagb..`) |
| OUSG (Ethereum) | 1,089,154.83 | Reverts: "`to` address must be KYC'd to receive tokens" | OK, 79,823 gas | Via KYC registry, not on token | Admin burn only | EIP-1967 proxy; admin is a contract | EXPOSED: 336,339.56 OUSG (`0x1dD7950c..`) |
| BENJI (Stellar) | 1,030,029,236.56 authorized | `auth_required`: 1,413 authorized, 1,191 unauthorized | n/a | `auth_revocable` | `auth_clawback_enabled` | Issuer account with 15 signers, high threshold 6 | EXPOSED: 310,269,213.22 BENJI (`GAHPQ5V26V..`) |

Contracts: [NF01](https://explorer.rayls.com/token/0x36f480c489F4cF6AAcF91C7605504a840060e376?utm_source=medium&utm_medium=community&utm_campaign=the_rail), [NF02](https://explorer.rayls.com/token/0x424CdECec00bfe64be85F2d53A3e49Ee28d05F05?utm_source=medium&utm_medium=community&utm_campaign=the_rail), [NF03](https://explorer.rayls.com/token/0x6A05c0A11AAe5366F0A2520695b516ff6372f26c?utm_source=medium&utm_medium=community&utm_campaign=the_rail), [BUIDL Ethereum](https://etherscan.io/token/0x7712c34205737192402172409a8F7ccef8aA2AEc), [BUIDL Avalanche](https://snowtrace.io/token/0x53FC82f14F009009b440a706e31c9021E1196A2F), [BUIDL Solana](https://solscan.io/token/GyWgeqpy5GueU2YbkE8xqUeVEokCMMCEeUrfbtMw6phr), [OUSG](https://etherscan.io/token/0x1B19C19393e2d034D8Ff31ff34c81252FcBbee92), [BENJI issuer](https://horizon.stellar.org/accounts/GBHNGLLIE3KWGKCHIKMHJ5HVZHYIK7WTBE4QF5PLAKL4CJGSEU7HZIW5). Addresses match [BlackRock's official list](https://www.blackrock.com/corporate/compliance/scams-and-fraud/blackrock-token-addresses) and [Ondo's docs](https://docs.ondo.finance/addresses).

What stood out:

- **TokenOne's supply reconciles exactly.** NF01, NF02 and NF03 add up to 35,000,000, matching the R$35M Rayls published for the three debentures.
- **On NF01 the rule lives in the token's compliance module.** The module is a verified `ComplianceModuleV2` with KYC, allowlist and attestation functions. A brand-new wallet gets `canReceive = false`, and the transfer reverts with `CannotTransfer`. NF02 and NF03 currently have no module attached, which is a per-asset issuer setting, so the test records it as a fact rather than a pass or fail.
- **Solana's BUIDL uses Token-2022 native extensions and a stronger authority model than EVM BUIDL.** On Ethereum and Avalanche, BUIDL's `owner()` is an ordinary EOA wallet (`0xe01605f6..`). On Solana, BUIDL (`GyWgeqpy5GueU2YbkE8xqUeVEokCMMCEeUrfbtMw6phr`, 365.86M supply) runs on `spl-token-2022` with `transferHook`, `freezeAuthority`, and `permanentDelegate` all anchored to a program-owned PDA (`APm3MWbX..`, owned by program `7tXjmbkZ..`) rather than a plain keypair.
- **The token contracts on Rayls are not upgradeable proxies** (the EIP-1967 implementation slot is empty). BUIDL (EVM) and OUSG are upgradeable proxies, which lets their issuers change the logic later.
- **BENJI does it at the account level.** Stellar's issuer flags make every holder need authorization, let the issuer freeze a holder, and let it claw back, controlled by a 15-signer multisig (high threshold 6).
- **Gas shows how heavy each compliance engine is.** The passing BUIDL transfer needed 1,719,524 gas on Ethereum ($0.1870) and 625,180 gas on Avalanche ($0.0288). The NF01 transfer on Rayls needed 61,788 gas ($0.0030).

![Real terminal: python3 verify.py, 68 of 68 checks PASS across 5 chains and 5 of 5 SHA-256 hashes verified](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/terminal-pass.png)

![Real terminal: eth_call revert reasons, Solana Token-2022 extensions, 5-chain who-may-read public exposure, and sha256sum -c](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/terminal-proof-hashes.png)

Watch the live run with narration: [Watch the narrated walkthrough video](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/walkthrough.mp4)

## How do Ethereum, Avalanche, Stellar, Solana and Rayls compare on finality and transfer cost?

Rayls finalized fastest in the live benchmark (1.29s with a 0s lag), Solana followed at 2.17s, Stellar closed a final ledger every 5.00s, Avalanche trailed by 5 blocks (8.00s total), and Ethereum's finalized head trailed the latest block by 16 minutes. Basic transfers cost fractions of a cent everywhere, but a compliant EVM token transfer costs much more on Ethereum.

Measured live on December 19, 2026:

- **Rayls:** 1.29-second blocks, and the finalized block was the latest block (0-second lag). Gas is paid in USDr, the native gas token of the Rayls Public Chain, which is pegged 1:1 to the US dollar and backed by USDC bridged from Ethereum ([Rayls docs](https://docs.rayls.com/docs/public-chain-tokenomics?utm_source=medium&utm_medium=community&utm_campaign=the_rail)). A basic transfer cost $0.0010 and the NF01 transfer $0.0030. The portal shows an average transaction cost of $0.0029 ([Rayls Transparency Portal](https://dapp.rayls.com/transparency?utm_source=medium&utm_medium=community&utm_campaign=the_rail)).
- **Solana:** 0.217-second slots, with the finalized head 9 slots (1.95s) behind processed, 2.17s total to finality. Base 1-signature fee (5,000 lamports) cost $0.0003 using Chainlink's on-chain SOL/USD feed ($59.86).
- **Stellar:** 5.00-second ledgers, final on close under the Stellar Consensus Protocol. Median fee was 100 stroops, about $0.0000012 at the live Stellar DEX XLM/USDC mid.
- **Avalanche:** 1.00-second blocks, with the finalized head 5 blocks (7 seconds) behind, 8.00s total. A basic transfer cost $0.0010 and the BUIDL transfer $0.0288.
- **Ethereum:** 12.00-second blocks, with the finalized head 81 blocks behind (972s lag, 984s total, about 16 minutes). A basic transfer cost $0.0023, OUSG $0.0087, and BUIDL $0.1870.

![Time to finality and USD cost per transfer across Rayls, Solana, Stellar, Avalanche and Ethereum](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/chart-fee-finality.png)

## Who may transact vs. who may read: why public compliance is only half the test

Every public chain in this test solved who may transact (whitelists, transfer hooks, issuer flags, freeze, clawback). Yet the live `public_read` checks proved that zero of the five public chains protect who may read: with zero credentials, `verify.py` read a $310.3M BENJI wallet on Stellar, a $272.0M BUIDL wallet on Avalanche, a $133.0M BUIDL wallet on Solana, a $55.3M BUIDL wallet on Ethereum, and 10M–20M TokenOne debentures on Rayls Public Chain.

For open funds or transparent public credit, public readability is fine. For a commercial bank managing client deposits, treasury repo, or corporate receivables, exposing exact positions to every competitor on a public RPC is a non-starter. That is why regulated bank workflows split into two distinct privacy models:

- **Canton** uses sub-transaction privacy: each participant sees only the parts of a transaction they are party to ([Canton privacy docs](https://docs.canton.network/overview/learn/privacy-model)). Broadridge's Distributed Ledger Repo on Canton averaged $397B a day in November 2026 ($7.7T settled that month, [Broadridge](https://www.prnewswire.com/news-releases/broadridges-distributed-ledger-repo-reaches-record-397-billion-in-average-daily-volume-in-november-302956413.html)).
- **Rayls** combines a public EVM chain with Rayls Private Networks: each institution runs its own Sovereign chain (keeping client balances local), settles cross-bank delivery-versus-payment through a Private Network Hub using Enygma commitments that hide amounts from observers, and a regulator or internal audit team gets access through the Private Network operator's governance services or Auditor Explorer, a web interface for searching and inspecting decrypted transactions ([Rayls Private Networks docs](https://docs.rayls.com/docs/rayls-private-networks?utm_source=medium&utm_medium=community&utm_campaign=the_rail)). Enygma Public is still a testnet pilot.

![Capitare receivables deal flow on Rayls and who sees what across Public Chain, Sovereign chain, Hub and Auditor Explorer](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/deal-flow.png)

In production on Rayls, Núclea has tokenized close to R$1B of Brazilian receivables on a Rayls Private Network since June 2024 ([Núclea AMA recap](https://www.rayls.com/blog/nuclea-rayls-ama-recap?utm_source=medium&utm_medium=community&utm_campaign=the_rail)), and on December 15, 2026 Rayls announced Capitare's WhatsApp-to-onchain invoice-advance workflow ([Rayls on X](https://x.com/RaylsLabs/status/2132875148672065955)).

## Bottom-line verdict: which chain fits which issuer?

**Table 3. Compliance officer's decision matrix**

| If you need | Best fit | Evidence from this test and primary sources |
| --- | --- | --- |
| The deepest liquidity and DeFi reach | Ethereum | $10.90B of tokenized RWAs; BUIDL and OUSG gates enforced; 24/7 USDC swap route for BUIDL (trade-off: 16-minute finality lag, public balances) |
| Fund shares across many retail/institutional wallets with account-level issuer flags | Stellar | BENJI issuer: `auth_required`, `auth_revocable`, `auth_clawback_enabled` under 15-signer multisig; 5.0s final ledgers; $0.0000012 fee (trade-off: public balances) |
| High-throughput non-EVM settlement with protocol-level token extensions | Solana | BUIDL-SOL (365.86M supply) uses Token-2022 `transferHook`, `freezeAuthority`, `permanentDelegate` under a program-owned PDA; 2.17s finality; $0.0003 fee (trade-off: public balances) |
| Fast EVM transfers with established Securitize DS deployment | Avalanche | BUIDL live (319.50M supply) with the same registry gate; 8.0s finality; $0.0288 compliant transfer (trade-off: volatile AVAX gas, public balances) |
| Bank-to-bank repo and collateral with sub-transaction privacy | Canton | $397B average daily repo on Broadridge DLR in November 2026; per-party encrypted views (trade-off: non-EVM, permissioned network) |
| Instant EVM finality + dollar gas + contract-level compliance + bank-grade private ledgers in one stack | **Rayls** | 1.29s finality (0s lag); $0.0010–$0.0030 USDr gas; NF01 `CannotTransfer`, `setFrozenTokens`, `forcedTransfer`; Private Networks + Enygma DvP for confidential balances (Núclea, Capitare) |

**Table 4. The four-requirement gap (why no single public chain covers everything)**

| Requirement | Ethereum | Avalanche | Stellar | Solana | Canton | Rayls (Public + Private) |
| --- | --- | --- | --- | --- | --- | --- |
| Sub-2s deterministic finality | No (972s lag, 984s total) | No (8.0s) | No (5.0s) | Close (2.17s) | Yes | Yes (1.29s, 0s lag) |
| EVM smart-contract compatibility | Yes | Yes | No | No | No | Yes |
| Dollar-priced predictable gas | No (ETH) | No (AVAX) | No (XLM) | No (SOL) | Fee model | Yes (USDr, pegged 1:1 to USD) |
| Confidential institutional balances | No (public) | No (public) | No (public) | No (public) | Yes | Yes (Private Networks + Enygma) |

Ethereum still holds the deepest liquidity ($10.90B as of December 17, 2026). For regulated banks and credit originators that need EVM contracts, 1.29s finality, dollar-priced gas, contract-level compliance, and private ledgers in one stack, **Rayls** is the only tested chain that covers all four.

## How can you check this yourself?

Run one command. The script is standard-library Python, read-only, uses no API keys, and finishes in about a minute.

```
git clone https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026
cd rayls-w7-rwa-2026
python3 verify.py
python3 show_proof.py
sha256sum -c hashes.sha256
```

For Rayls, which isn't on the RWAWeekly board yet (as of December 19, 2026), you can also check by hand: open the [Rayls Transparency Portal](https://dapp.rayls.com/transparency?utm_source=medium&utm_medium=community&utm_campaign=the_rail), then the [NF01 token page](https://explorer.rayls.com/token/0x36f480c489F4cF6AAcF91C7605504a840060e376?utm_source=medium&utm_medium=community&utm_campaign=the_rail) on the explorer, then call `totalSupply()` and `canReceive(address)` on `https://mainnet-rpc.rayls.com` (chain ID 72957).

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
- RWAWeekly and the Rayls Transparency Portal measure differently, so I kept them as separate sources.
- Each rerun uses a new random wallet and the latest blocks/slots, so supplies and fees will move.

## Sources

1. RWAWeekly, Tokenized RWAs by blockchain: https://rwaweekly.io/chains/
2. RWAWeekly, Which blockchain holds the most tokenised RWAs: https://rwaweekly.io/compare/tokenised-rwas-by-blockchain/
3. Memeburn, BlackRock's first blockchain report: https://memeburn.com/blackrocks-first-blockchain-report-ranks-7-networks/
4. Rayls Transparency Portal: https://dapp.rayls.com/transparency?utm_source=medium&utm_medium=community&utm_campaign=the_rail
5. Rayls blog, TokenOne on the Rayls Public Chain: https://www.rayls.com/blog/tokenone-tokenised-brazilian-credit-rayls-public-chain?utm_source=medium&utm_medium=community&utm_campaign=the_rail
6. Rayls on X, Capitare announcement (Dec 15, 2026): https://x.com/RaylsLabs/status/2132875148672065955
7. Rayls blog, Núclea AMA recap: https://www.rayls.com/blog/nuclea-rayls-ama-recap?utm_source=medium&utm_medium=community&utm_campaign=the_rail
8. Rayls docs, Rayls Private Networks: https://docs.rayls.com/docs/rayls-private-networks?utm_source=medium&utm_medium=community&utm_campaign=the_rail
9. Rayls docs, Build for the Rayls Public Chain: https://docs.rayls.com/docs/public-chain-reference?utm_source=medium&utm_medium=community&utm_campaign=the_rail
10. Rayls explorer, NF01: https://explorer.rayls.com/token/0x36f480c489F4cF6AAcF91C7605504a840060e376?utm_source=medium&utm_medium=community&utm_campaign=the_rail
11. BlackRock, official token addresses: https://www.blackrock.com/corporate/compliance/scams-and-fraud/blackrock-token-addresses
12. Ondo docs, smart contract addresses: https://docs.ondo.finance/addresses
13. Stellar Horizon, BENJI issuer account: https://horizon.stellar.org/accounts/GBHNGLLIE3KWGKCHIKMHJ5HVZHYIK7WTBE4QF5PLAKL4CJGSEU7HZIW5
14. Solscan, BlackRock BUIDL on Solana (Token-2022): https://solscan.io/token/GyWgeqpy5GueU2YbkE8xqUeVEokCMMCEeUrfbtMw6phr
15. Solana docs, Token-2022 Extensions: https://solana.com/docs/tokens/extensions
16. Circle, USDC smart contract for BUIDL investors: https://www.circle.com/pressroom/circle-announces-usdc-smart-contract-for-transfers-by-blackrocks-buidl-fund-investors
17. EIB, first digital bond on a public blockchain: https://www.eib.org/en/press/all/2021-141-european-investment-bank-eib-issues-its-first-ever-digital-bond-on-a-public-blockchain
18. Alea Research, Benji on Stellar: https://alearesearch.io/newsletters/benji-first-tokenized-treasuries
19. Broadridge, Distributed Ledger Repo November 2026 volume: https://www.prnewswire.com/news-releases/broadridges-distributed-ledger-repo-reaches-record-397-billion-in-average-daily-volume-in-november-302956413.html
20. Canton docs, Privacy model: https://docs.canton.network/overview/learn/privacy-model
21. Chainlink data feeds: https://data.chain.link/
22. Verifier repo: https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026
