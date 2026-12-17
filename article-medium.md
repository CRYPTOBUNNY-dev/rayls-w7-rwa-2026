# What is the best blockchain for RWA tokenization in 2026?

There is no single best blockchain for RWA tokenization in 2026: the right chain depends on what the issuer needs most. Ethereum is the default for liquidity, Stellar for fund distribution, Canton and private bank ledgers for bank-to-bank workflows, and Rayls for regulated assets that need contract-level compliance on a public EVM chain plus a private ledger for each bank.

![What is the best blockchain for RWA tokenization in 2026? The Compliance Officer's RWA Test, 54 of 54 live checks](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/cover-medium.png)

As of December 17, 2026, I ran the same read-only compliance test on six live RWA tokens across Ethereum, Avalanche, Rayls and Stellar. All 54 checks passed, and every raw output is SHA-256 hashed so anyone can rerun it with one command.

**Key takeaways**

- Ethereum holds $10.90B of the $22.38B on the RWAWeekly board, about half the market ([RWAWeekly](https://rwaweekly.io/compare/tokenised-rwas-by-blockchain/)).
- BUIDL, OUSG, BENJI and TokenOne's NF01 all refused a brand-new wallet in a live test, each with its own on-chain reason.
- On Rayls, the finalized block was the latest block, and an NF01 transfer cost about $0.003 in dollar-priced gas.
- Every token tested gives its issuer strong powers (freeze, forced move or clawback, pause). The real question is who holds those keys and who can see what.

## Which blockchains hold the most tokenized RWAs in 2026?

Ethereum leads by a wide margin, Stellar is second, and the rest of the market is spread across more than a dozen chains. Rayls is newer and smaller, and its figures come from its own Transparency Portal.

As of December 17, 2026, the RWAWeekly board tracks 17 chains with at least $1M in tokenized RWAs: Ethereum $10.90B, Stellar $4.21B, BNB Chain $3.41B, Solana $1.80B, Arbitrum $877.8M and Avalanche $588.4M ([RWAWeekly chains](https://rwaweekly.io/chains/)). BlackRock's first blockchain report, released December 2, 2026, puts Ethereum at about 51% of tokenized real-world assets ([Memeburn on the BlackRock report](https://memeburn.com/blackrocks-first-blockchain-report-ranks-7-networks/)).

Rayls isn't on the RWAWeekly board yet. The Rayls Transparency Portal shows $6.1M in tokenized RWAs on the Rayls Public Chain, which has been live since 30 April 2026 ([Rayls Transparency Portal](https://dapp.rayls.com/transparency)). TokenOne's NF01, NF02 and NF03 debentures there are worth R$35M (about $6.3M) at issue ([Rayls blog](https://www.rayls.com/blog/tokenone-tokenised-brazilian-credit-rayls-public-chain)).

![Where tokenized RWAs live today: RWAWeekly top 8 chains, plus the Rayls Transparency Portal as a separate source](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/chart-rwa-market.png)

**Table 1. RWA market and where the cash leg settles (as of December 17, 2026)**

| Chain | Tokenized RWA value (source) | Real deployments | Where the cash leg settles |
| --- | --- | --- | --- |
| Ethereum | $10.90B (RWAWeekly) | BlackRock BUIDL, Ondo OUSG, EIB EUR 100m digital bond (2021) | Stablecoins. Circle's smart contract lets BUIDL holders swap shares for USDC, 24/7. The EIB bond was selected by Banque de France for its CBDC experiments |
| Stellar | $4.21B (RWAWeekly) | Franklin Templeton BENJI | Off-chain, through the fund. BENJI shares live on Stellar, and redemptions wait for a business day (Alea) |
| Avalanche | $588.4M (RWAWeekly) | BlackRock BUIDL (319.4M tokens on-chain in my test) | Same as BUIDL on Ethereum |
| Canton | Not on the RWAWeekly board | Broadridge Distributed Ledger Repo: $397B average daily repo volume in November 2026, $7.7T settled that month | Bank-to-bank repo and collateral between permissioned participants |
| Rayls | $6.1M (Rayls Transparency Portal) | TokenOne debentures (R$35M), Capitare receivables (announced Dec 15, 2026), Núclea (close to R$1B on a Rayls Private Network) | USDr is the dollar gas token on the public chain. On Private Networks, Enygma DvP settles token swaps in one step on the Hub |

Sources: [RWAWeekly](https://rwaweekly.io/chains/), [Circle](https://www.circle.com/pressroom/circle-announces-usdc-smart-contract-for-transfers-by-blackrocks-buidl-fund-investors), [EIB](https://www.eib.org/en/press/all/2021-141-european-investment-bank-eib-issues-its-first-ever-digital-bond-on-a-public-blockchain), [Alea](https://alearesearch.io/newsletters/benji-first-tokenized-treasuries), [Broadridge](https://www.prnewswire.com/news-releases/broadridges-distributed-ledger-repo-reaches-record-397-billion-in-average-daily-volume-in-november-302956413.html), [Rayls docs](https://docs.rayls.com/docs/rayls-private-networks), [Núclea AMA recap](https://www.rayls.com/blog/nuclea-rayls-ama-recap).

## What does a compliance officer check on an RWA token?

Five questions: is the supply real, can a stranger receive the token, can the issuer freeze it, can the issuer move or claw it back, and can the issuer pause it. I added two more: is the contract upgradeable, and what kind of key controls it.

The Compliance Officer's RWA Test asks every token the same questions, live:

1. **Supply.** Read `totalSupply` at the address the issuer publishes, and reconcile it with the issuer's own figure where one exists.
2. **Receive gate.** Simulate a real `transfer` with `eth_call` from a real holder to a brand-new wallet, and record the exact revert. Then run a passing control: the same call to an approved wallet must succeed.
3. **Freeze.** Check the freeze function in the deployed bytecode and read its state.
4. **Forced transfer or recovery.** Check `forcedTransfer`, `seize`, admin burn or clawback.
5. **Pause, cost and finality.** Read the pause flag, and measure block time, finality and the USD cost of a transfer on each chain.

It makes no transactions and uses no keys. Every call is pinned to one block per chain.

## What did the live test find?

All four token families block a fresh wallet, and all of them give the issuer freeze, forced-move or clawback powers. They differ in where the rule lives, who holds the keys, and whether the code can be upgraded.

![The Compliance Officer's RWA Test scorecard: 6 tokens, 54 of 54 checks pass](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/scorecard.png)

**Table 2. The Compliance Officer's RWA Test scorecard (December 17, 2026, 12:27 UTC)**

| Token (chain) | Supply at pinned block | Fresh wallet (eth_call) | Passing control | Freeze | Forced move | Pause | Code and admin key |
| --- | --- | --- | --- | --- | --- | --- | --- |
| NF01, TokenOne (Rayls) | 10,000,000 | Reverts: `CannotTransfer` | OK, 61,788 gas | `setFrozenTokens` | `forcedTransfer` | Yes | Not upgradeable; 4 roles on one issuer EOA |
| NF02 / NF03, TokenOne (Rayls) | 20,000,000 / 5,000,000 | No compliance module attached; the issuer can attach one with `setCompliance` | OK, 37,214 gas | `setFrozenTokens` | `forcedTransfer` | Yes | Not upgradeable; same issuer EOA |
| BUIDL (Ethereum) | 160,536,472.03 | Reverts: "Wallet not in registry service" | OK, 1,713,775 gas | Investor lock | `seize` | Yes | Upgradeable proxy; owner is an EOA |
| BUIDL (Avalanche) | 319,435,166.76 | Reverts: "Wallet not in registry service" | OK, 619,570 gas | Investor lock | `seize` | Yes | ERC-1967 proxy; same owner EOA |
| OUSG (Ethereum) | 1,089,987.80 | Reverts: "`to` address must be KYC'd to receive tokens" | OK, 79,823 gas | Through the KYC registry, not on the token | Admin burn only | Yes | EIP-1967 proxy; admin is a contract |
| BENJI (Stellar) | 1,159,694,079.54 in authorized accounts | `auth_required`: 1,412 authorized, 1,187 not authorized | n/a | `auth_revocable` | `auth_clawback_enabled` | n/a | Issuer account with 15 signers, high threshold 6 |

Contracts: [NF01](https://explorer.rayls.com/token/0x36f480c489F4cF6AAcF91C7605504a840060e376), [NF02](https://explorer.rayls.com/token/0x424CdECec00bfe64be85F2d53A3e49Ee28d05F05), [NF03](https://explorer.rayls.com/token/0x6A05c0A11AAe5366F0A2520695b516ff6372f26c), [BUIDL Ethereum](https://etherscan.io/token/0x7712c34205737192402172409a8F7ccef8aA2AEc), [BUIDL Avalanche](https://snowtrace.io/token/0x53FC82f14F009009b440a706e31c9021E1196A2F), [OUSG](https://etherscan.io/token/0x1B19C19393e2d034D8Ff31ff34c81252FcBbee92), [BENJI issuer](https://horizon.stellar.org/accounts/GBHNGLLIE3KWGKCHIKMHJ5HVZHYIK7WTBE4QF5PLAKL4CJGSEU7HZIW5). Addresses match [BlackRock's official list](https://www.blackrock.com/corporate/compliance/scams-and-fraud/blackrock-token-addresses) and [Ondo's docs](https://docs.ondo.finance/addresses).

What stood out:

- **TokenOne's supply reconciles exactly.** NF01, NF02 and NF03 add up to 35,000,000, matching the R$35M Rayls published for the three debentures.
- **On NF01 the rule lives in the token's compliance module.** The module is a verified `ComplianceModuleV2` with KYC, allowlist and attestation functions. A brand-new wallet gets `canReceive = false`, and the transfer reverts with `CannotTransfer`. NF02 and NF03 currently have no module attached, which is a per-asset issuer setting, so the test records it as a fact rather than a pass or fail.
- **The token contracts on Rayls are not upgradeable proxies** (the EIP-1967 implementation slot is empty). BUIDL and OUSG are upgradeable proxies, which lets their issuers change the logic later.
- **BENJI does it at the account level.** Stellar's issuer flags make every holder need authorization, let the issuer freeze a holder, and let it claw back. The issuer account's home domain is franklintempleton.com.
- **Gas shows how heavy each compliance engine is.** The passing BUIDL transfer needed 1,713,775 gas on Ethereum. The NF01 transfer needed 61,788.

![Real terminal: python3 verify.py, 54 of 54 checks PASS and 4 of 4 SHA-256 hashes verified](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/terminal-pass.png)

![Real terminal: eth_call revert reasons for a fresh wallet, passing controls, and sha256sum -c](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/terminal-proof-hashes.png)

Watch the live run with narration: [YOUTUBE_URL]

## How do Ethereum, Avalanche, Stellar and Rayls compare on finality and transfer cost?

Rayls and Avalanche finalize in seconds, Stellar closes a final ledger every 5 seconds, and Ethereum's finalized head trailed the latest block by about 13 minutes. Basic transfers cost fractions of a cent everywhere, but a compliant token transfer can cost much more.

Measured live on December 17, 2026:

- **Rayls:** 1.29-second blocks, and the finalized block was the latest block. Gas is paid in USDr, a dollar stablecoin backed 1:1 by USDC ([Rayls docs](https://docs.rayls.com/docs/public-chain-reference)). A basic transfer cost $0.0010 and the NF01 transfer about $0.0030. The portal shows an average transaction cost of $0.0029 ([Rayls Transparency Portal](https://dapp.rayls.com/transparency)).
- **Avalanche:** 0.87-second blocks, with the finalized head 4 blocks (6 seconds) behind. A basic transfer cost $0.0009 and the BUIDL transfer about $0.028.
- **Stellar:** 5.0-second ledgers, and a closed ledger is final. A payment cost about $0.0000012.
- **Ethereum:** 12.12-second blocks, with the finalized head 67 blocks (804 seconds) behind. A basic transfer cost $0.0040, the BUIDL transfer about $0.33 and the OUSG transfer about $0.015.

![Live benchmark: time to finality and USD cost per transfer on Rayls, Avalanche, Stellar and Ethereum](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/chart-fee-finality.png)

USD conversion used Chainlink's on-chain ETH/USD and AVAX/USD feeds and the Stellar DEX XLM/USDC order book. Fees change block to block, so rerun the script for today's numbers.

## Who can see what on each chain?

On Ethereum, Avalanche and Stellar, every balance and transfer is public. Canton shows each party only its own part of a transaction. On Rayls, the public chain is open, while each bank's private ledger is shielded from the public, not from the auditor.

- **Ethereum, Avalanche and Stellar:** anyone can read supply, holders and transfers. Investor identity sits with the issuer or its transfer agent.
- **Canton:** sub-transaction privacy. A transaction is split into views, each view is encrypted to its recipients, and the synchronizer delivers only the views each participant is entitled to. A regulator can be added as an observer on a contract ([Canton docs](https://docs.canton.network/overview/learn/privacy-model)).
- **Rayls:** the Rayls Public Chain is public, as TokenOne's debentures show. In a Rayls Private Network, each institution runs its own Rayls Sovereign chain, and activity inside it stays there. The Private Network Hub holds registries, encrypted message batches and Enygma commitments that hide amounts, and the operator's Auditor Explorer searches decrypted cross-chain transactions ([Rayls docs](https://docs.rayls.com/docs/rayls-private-networks)). In short: shielded from the public, not from the auditor. Enygma Public is a testnet pilot.

![Capitare receivables on Rayls: request, registrar check, tokenised on Rayls, funded from a tokenised fund, and who sees what](https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/assets/deal-flow.png)

Capitare, which Rayls calls Brazil's largest white-label capital markets platform, is moving its receivables financing onto Rayls. A business asks for an advance over WhatsApp, each invoice is verified with Brazil's licensed registrars, tokenised on Rayls and funded from a tokenised fund, with every step recorded onchain ([Rayls on X, Dec 15, 2026](https://x.com/RaylsLabs/status/2132875148672065955)). Núclea, Brazil's bank-owned financial market infrastructure, has tokenised receivables on a Rayls Private Network in production since June 2024, close to R$1 billion so far ([Rayls blog](https://www.rayls.com/blog/nuclea-rayls-ama-recap)).

## Which chain should a compliance officer pick?

Pick by the job, not the brand. The matrix below maps each issuer need to the chain whose live evidence fits it best.

**Table 3. Compliance Officer's Decision Matrix**

| If you need | Best fit | Evidence from this test and primary sources |
| --- | --- | --- |
| The deepest liquidity and DeFi reach | Ethereum | $10.90B of tokenized RWAs; BUIDL and OUSG gates enforced; USDC swap route for BUIDL |
| Fund shares spread across many wallets, with issuer control at the account level | Stellar | BENJI issuer: auth_required, revocable and clawback all on; 15-signer issuer account; 5-second final ledgers |
| Bank-to-bank repo and collateral with sub-transaction privacy | Canton | $397B average daily repo on Broadridge DLR in November 2026; views encrypted per party |
| Cheap EVM transfers with fast finality | Avalanche | BUIDL live with the same registry gate; finalized head 6 seconds behind |
| Regulated securities with transfer rules in the token on a public EVM, dollar-priced gas, and private ledgers per bank | Rayls | NF01 `CannotTransfer` gate; freeze and forced transfer on all three TokenOne debentures; finalized block = latest block; USDr gas; Núclea and Capitare in production |

## How can you check this yourself?

Run one command. The script is standard-library Python, read-only, and finishes in about 45 seconds.

```
git clone https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026
cd rayls-w7-rwa-2026
python3 verify.py
sha256sum -c hashes.sha256
```

For Rayls, which isn't on the RWAWeekly board yet, you can also check by hand: open the [Rayls Transparency Portal](https://dapp.rayls.com/transparency), then the [NF01 token page](https://explorer.rayls.com/token/0x36f480c489F4cF6AAcF91C7605504a840060e376) on the explorer, then call `totalSupply()` and `canReceive(address)` on `https://mainnet-rpc.rayls.com` (chain ID 72957).

The SHA-256 hashes of this run's raw files:

```
23d449b75a57fa1301fd7591e8760713d2f746f0e5f289e9450f3a1468734d29  raw/bench.json
09742bddcdfb44cb6f38183e52aad6f24d23a4136fec73f2a7bba0520b2e6b0f  raw/checks.json
6afed33bbc5fef8e5b265d548a5d5b25c496bda530714d559f0458cae8c4e78a  raw/evm_tokens.json
c3392fb1dba2d7a265000691beb137ca14bbe20d8745bd9d99cef46c6e55fe5d  raw/stellar_benji.json
```

## What are the limits of this test?

It shows what each contract enforces at one pinned block. It isn't legal advice, and it doesn't replace a review of the offering documents.

- `eth_call` simulates a transfer without sending it. A rule can change if an issuer attaches a module, changes roles or upgrades a proxy.
- Canton was covered from primary docs and Broadridge's published figures, not by the script.
- RWAWeekly and the Rayls Transparency Portal measure differently, so I kept them as separate sources.
- Each rerun uses a new random wallet and the latest blocks, so supplies and fees will move.

## Sources

1. RWAWeekly, Tokenized RWAs by blockchain: https://rwaweekly.io/chains/
2. RWAWeekly, Which blockchain holds the most tokenised RWAs: https://rwaweekly.io/compare/tokenised-rwas-by-blockchain/
3. Memeburn, BlackRock's first blockchain report: https://memeburn.com/blackrocks-first-blockchain-report-ranks-7-networks/
4. Rayls Transparency Portal: https://dapp.rayls.com/transparency
5. Rayls blog, TokenOne on the Rayls Public Chain: https://www.rayls.com/blog/tokenone-tokenised-brazilian-credit-rayls-public-chain
6. Rayls on X, Capitare announcement (Dec 15, 2026): https://x.com/RaylsLabs/status/2132875148672065955
7. Rayls blog, Núclea AMA recap: https://www.rayls.com/blog/nuclea-rayls-ama-recap
8. Rayls docs, Rayls Private Networks: https://docs.rayls.com/docs/rayls-private-networks
9. Rayls docs, Build for the Rayls Public Chain: https://docs.rayls.com/docs/public-chain-reference
10. Rayls explorer, NF01: https://explorer.rayls.com/token/0x36f480c489F4cF6AAcF91C7605504a840060e376
11. BlackRock, official token addresses: https://www.blackrock.com/corporate/compliance/scams-and-fraud/blackrock-token-addresses
12. Ondo docs, smart contract addresses: https://docs.ondo.finance/addresses
13. Stellar Horizon, BENJI issuer account: https://horizon.stellar.org/accounts/GBHNGLLIE3KWGKCHIKMHJ5HVZHYIK7WTBE4QF5PLAKL4CJGSEU7HZIW5
14. Circle, USDC smart contract for BUIDL investors: https://www.circle.com/pressroom/circle-announces-usdc-smart-contract-for-transfers-by-blackrocks-buidl-fund-investors
15. EIB, first digital bond on a public blockchain: https://www.eib.org/en/press/all/2021-141-european-investment-bank-eib-issues-its-first-ever-digital-bond-on-a-public-blockchain
16. Alea Research, Benji on Stellar: https://alearesearch.io/newsletters/benji-first-tokenized-treasuries
17. Broadridge, Distributed Ledger Repo November 2026 volume: https://www.prnewswire.com/news-releases/broadridges-distributed-ledger-repo-reaches-record-397-billion-in-average-daily-volume-in-november-302956413.html
18. Canton docs, Privacy model: https://docs.canton.network/overview/learn/privacy-model
19. Chainlink data feeds: https://data.chain.link/
20. Verifier repo: https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026
