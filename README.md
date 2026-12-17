# The Compliance Officer's RWA Test

Live, read-only verification behind the Deep Answer **"What is the best blockchain for RWA tokenization in 2026?"** (Rayls Rail, December 2026 Week 3).

One command asks six live RWA tokens on four chains the same compliance questions, writes every raw response to `raw/`, and hashes it.

```
python3 verify.py          # standard library only, no keys, no transactions, ~45 s
sha256sum -c hashes.sha256 # re-check the raw files
python3 show_proof.py      # print the eth_call revert evidence and passing controls
```

## What it checks

| # | Check | How |
| --- | --- | --- |
| 1 | Supply | `totalSupply` at the issuer-published address; TokenOne NF01+NF02+NF03 reconciled to the issuer-stated R$35M |
| 2 | Receive gate | `eth_call` of a real `transfer` from a real holder to a brand-new random wallet (revert reason recorded), plus a passing control to an approved wallet |
| 3 | Freeze | freeze function in the deployed bytecode plus a live read |
| 4 | Forced transfer / recovery | `forcedTransfer`, `seize`, admin burn, or Stellar clawback |
| 5 | Pause, cost, finality | pause flag; block time, gap to the finalized block, USD cost of a basic transfer and of the token's own transfer |
| + | Admin and upgradeability | EIP-1967 implementation and admin slots, custom proxy target, role holders, `eth_getCode` to tell EOAs from contracts |

## Tokens and chains

| Key | Chain | Address | Issuer source |
| --- | --- | --- | --- |
| NF01 | Rayls mainnet (72957) | `0x36f480c489F4cF6AAcF91C7605504a840060e376` | rayls.com TokenOne blog |
| NF02 | Rayls mainnet | `0x424CdECec00bfe64be85F2d53A3e49Ee28d05F05` | rayls.com TokenOne blog |
| NF03 | Rayls mainnet | `0x6A05c0A11AAe5366F0A2520695b516ff6372f26c` | rayls.com TokenOne blog |
| BUIDL | Ethereum (1) | `0x7712c34205737192402172409a8F7ccef8aA2AEc` | BlackRock official token addresses |
| BUIDL | Avalanche (43114) | `0x53FC82f14F009009b440a706e31c9021E1196A2F` | BlackRock official token addresses |
| OUSG | Ethereum | `0x1B19C19393e2d034D8Ff31ff34c81252FcBbee92` | Ondo docs |
| BENJI | Stellar mainnet | issuer `GBHNGLLIE3KWGKCHIKMHJ5HVZHYIK7WTBE4QF5PLAKL4CJGSEU7HZIW5` | Horizon, home_domain franklintempleton.com |

## Scorecard of the committed run (2026-12-17 12:27:33 UTC, 54/54 PASS)

| Token | Fresh wallet | Passing control | Freeze | Forced move | Pause | Code / admin key |
| --- | --- | --- | --- | --- | --- | --- |
| NF01 | reverts `CannotTransfer` | OK, 61,788 gas | setFrozenTokens | forcedTransfer | yes | not upgradeable; 4 roles on one issuer EOA |
| NF02 / NF03 | no compliance module attached (issuer setting) | OK, 37,214 gas | setFrozenTokens | forcedTransfer | yes | not upgradeable; same EOA |
| BUIDL (ETH) | reverts "Wallet not in registry service" | OK, 1,713,775 gas | investor lock | seize | yes | upgradeable proxy; owner EOA |
| BUIDL (AVAX) | reverts "Wallet not in registry service" | OK, 619,570 gas | investor lock | seize | yes | ERC-1967 proxy; owner EOA |
| OUSG | reverts "`to` address must be KYC'd" | OK, 79,823 gas | via KYC registry | admin burn | yes | EIP-1967 proxy; contract admin |
| BENJI | auth_required (1,412 authorized / 1,187 not) | n/a | auth_revocable | clawback | n/a | 15 signers, high threshold 6 |

| Chain | Avg block | Gap to finalized | Basic transfer (USD) |
| --- | --- | --- | --- |
| Rayls | 1.29 s | 0 s (finalized = latest) | $0.0010 (USDr gas) |
| Avalanche | 0.87 s | 6 s (4 blocks) | $0.0009 |
| Stellar | 5.0 s | final on ledger close | $0.0000012 |
| Ethereum | 12.12 s | 804 s (67 blocks) | $0.0040 |

USD conversion: Chainlink ETH/USD and AVAX/USD on-chain feeds (read on Ethereum), USDr on Rayls, Stellar DEX XLM/USDC order book.

## Files

- `verify.py`, `lib/`: the verifier (Python standard library)
- `raw/*.json`, `hashes.sha256`: committed run and its SHA-256 manifest
- `show_proof.py`: prints the eth_call evidence
- `assets/`: graphics, real terminal screenshots, narrated walkthrough (`walkthrough.mp4`)
- `article-medium.md`, `sources-plain.txt`, `binance-square.md`: the write-ups
- `index.html`, `binance-square.html`: web versions

## Limits

`eth_call` shows what a contract enforces at the pinned block; issuers can change modules, roles or proxy logic later. Not legal or investment advice. Each rerun uses a new random wallet and the latest blocks, so supplies and fees move. Canton is covered in the article from primary docs, not by this script.
