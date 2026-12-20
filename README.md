# The Compliance Officer's RWA Test

[![Verify proof](https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026/actions/workflows/verify.yml/badge.svg)](https://github.com/CRYPTOBUNNY-dev/rayls-w7-rwa-2026/actions/workflows/verify.yml)

Live, read-only verification behind the Deep Answer **"What is the best blockchain for RWA tokenization in 2026?"** (Rayls Rail, December 2026 Week 3).

The script asks **eight live RWA token deployments across five chains and three execution environments** (EVM: Ethereum, Avalanche, Rayls; Stellar native assets; and Solana SVM) the same compliance and privacy questions, writes every raw response to `raw/`, and hashes it.

```
python3 verify.py          # standard library only, no keys, no transactions, ~60-75 s
sha256sum -c hashes.sha256 # re-check all 6 raw JSON files (5 from the committed run + supplemental)
python3 verify_supplemental.py  # cross-platform: re-checks all 6 hashes and the supplemental USDY, TokenOne vault and Arbitrum BUIDL checks
python3 show_proof.py      # print EVM reverts, Solana Token-2022 extensions, and 5-chain public balance exposure
```

## What it checks

| # | Check | How |
| --- | --- | --- |
| 1 | Supply | `totalSupply` at the issuer-published address; TokenOne NF01+NF02+NF03 reconciled to the issuer-stated R$35M |
| 2 | Who may transact (gate) | EVM: `eth_call` of a real `transfer` to a brand-new random wallet (revert reason recorded) + passing control; Stellar: `auth_required`; Solana: Token-2022 `transferHook` |
| 3 | Freeze | Freeze function in deployed bytecode + live read, Stellar `auth_revocable`, or Solana `freezeAuthority` |
| 4 | Forced transfer / recovery | `forcedTransfer`, `seize`, admin burn, Stellar `auth_clawback_enabled`, or Solana Token-2022 `permanentDelegate` |
| 5 | Pause, cost, finality | Pause flag; block/slot time, gap to finalized head, USD cost of basic transfer and compliant token transfer |
| 6 | Who may read (privacy) | Unauthenticated public RPC / Horizon balance read on every tested token across all 5 chains |
| + | Admin and upgradeability | EIP-1967 implementation and admin slots, custom proxy target, role holders, `eth_getCode` (EOA vs contract), Solana authority account owner program (PDA vs plain keypair) |

## Tokens and chains

| Key | Chain (VM) | Address / Mint | Issuer source |
| --- | --- | --- | --- |
| NF01 | Rayls mainnet (72957, EVM) | `0x36f480c489F4cF6AAcF91C7605504a840060e376` | rayls.com TokenOne blog |
| NF02 | Rayls mainnet (EVM) | `0x424CdECec00bfe64be85F2d53A3e49Ee28d05F05` | rayls.com TokenOne blog |
| NF03 | Rayls mainnet (EVM) | `0x6A05c0A11AAe5366F0A2520695b516ff6372f26c` | rayls.com TokenOne blog |
| BUIDL-ETH | Ethereum (1, EVM) | `0x7712c34205737192402172409a8F7ccef8aA2AEc` | BlackRock official token addresses |
| BUIDL-AVAX | Avalanche (43114, EVM) | `0x53FC82f14F009009b440a706e31c9021E1196A2F` | BlackRock official token addresses |
| BUIDL-SOL | Solana mainnet (SVM / Token-2022) | `GyWgeqpy5GueU2YbkE8xqUeVEokCMMCEeUrfbtMw6phr` | BlackRock official token addresses |
| OUSG-ETH | Ethereum (EVM) | `0x1B19C19393e2d034D8Ff31ff34c81252FcBbee92` | Ondo docs |
| BENJI | Stellar mainnet (Stellar) | issuer `GBHNGLLIE3KWGKCHIKMHJ5HVZHYIK7WTBE4QF5PLAKL4CJGSEU7HZIW5` | Horizon, home_domain franklintempleton.com |

## Scorecard of the committed run (2026-12-19 06:25:55 UTC, 68/68 checks ran)

PASS means the live read-only check ran and recorded the on-chain state. It is not a compliance grade for any token or chain. NF02 and NF03 are TokenOne's other two debentures on Rayls; their supplies are reconciled in the supply check (NF01 + NF02 + NF03 = 35,000,000).

| Token | Fresh wallet / gate | Passing control | Freeze | Forced move | Code / admin key | Who may read? (public RPC) |
| --- | --- | --- | --- | --- | --- | --- |
| NF01 | reverts `CannotTransfer` | OK, 61,788 gas | `setFrozenTokens` | `forcedTransfer` | not upgradeable | Public read: 10,000,000 NF01 |
| BUIDL (ETH) | reverts "Wallet not in registry service" | OK, 1,719,524 gas | investor lock | `seize` | upgradeable proxy | Public read: 55,269,639.12 BUIDL |
| BUIDL (AVAX) | reverts "Wallet not in registry service" | OK, 625,180 gas | investor lock | `seize` | upgradeable proxy | Public read: 272,014,216.25 BUIDL |
| BUIDL (SOL) | Token-2022 `transferHook` (`FsE8mCJy..`) | protocol hook | `freezeAuthority` | `permanentDelegate` | Token-2022; authority is the program-owned PDA `APm3MWbX..`, owned by program `7tXjmbkZ..` (full addresses in `raw/solana_buidl.json`) | Public read: 133,027,426.06 BUIDL |
| OUSG (ETH) | reverts "`to` address must be KYC'd" | OK, 79,823 gas | via KYC registry | admin burn | EIP-1967 proxy; contract admin | Public read: 336,339.56 OUSG |
| BENJI (Stellar) | `auth_required` (1,413 auth / 1,191 not) | n/a | `auth_revocable` | `auth_clawback_enabled` | 15 signers, high threshold 6 | Public read: 310,269,213.22 BENJI |

| Chain | Avg block / slot | Gap to finalized | Basic transfer (USD) |
| --- | --- | --- | --- |
| Rayls | 1.29 s | 0 s (finalized = latest) | $0.0010 (USDr gas) |
| Solana | 0.217 s | 1.95 s (9 slots) | $0.0003 (5,000 lamports) |
| Stellar | 5.00 s | final on ledger close | $0.0000012 (100 stroops) |
| Avalanche | 1.00 s | 7 s (5 blocks) | $0.0010 |
| Ethereum | 12.00 s | 972 s (81 blocks) | $0.0023 |

Pinned values of the committed run: Rayls block 16,762,125, Ethereum block 26,662,598, Avalanche block 103,523,006 (`raw/bench.json`, `raw/evm_tokens.json`); Solana BUIDL mint read at slot 483,301,563 (`raw/solana_buidl.json`), slot-time benchmark at processed slot 483,301,299; Stellar benchmark at ledger 66,074,024 (`raw/bench.json`).

USD conversion (committed run, finished 2026-12-19 06:25:55 UTC, rates in `raw/bench.json`): Chainlink ETH/USD `0x5f4eC3Df9cbd43714FE2740f5E3616155c5b8419` ($1,561.08), AVAX/USD `0xFF3EEb22B5E3dE6e705b44749C2559d704923FD7` ($6.147) and SOL/USD `0x4ffC43a60e009B551865A93d232E33Fce9f01507` ($59.86), all on-chain feeds read on Ethereum; USDr at $1 on Rayls; Stellar DEX XLM/USDC order book mid (0.1209).

## Files

- `verify.py`, `lib/`: the verifier (Python standard library)
- `raw/*.json`, `hashes.sha256`: committed run plus `raw/supplemental_checks.json`, with a 6-file SHA-256 manifest
- `supplemental_checks.py`: live read-only supplemental checks (Ondo USDY on Ethereum; TokenOne vault RLSTKONE02 share delivery on Rayls Public Chain; BlackRock BUIDL on Arbitrum One), writes `raw/supplemental_checks.json`. The December 19 USDY and vault records are kept as committed; only the Arbitrum section is refreshed on a rerun
- `verify_supplemental.py`: offline, cross-platform check of all 6 hashes and the supplemental results
- `.github/workflows/verify.yml`: GitHub Actions run of `show_proof.py` and `verify_supplemental.py` on ubuntu-latest and windows-latest
- `show_proof.py`: prints EVM reverts, Solana Token-2022 extensions, and 5-chain public balance exposure
- `assets/`: graphics, real terminal screenshots, narrated walkthrough (`walkthrough.mp4`)
- Narrated walkthrough on YouTube: https://youtu.be/vKROCpZUgUQ
- Deep Answer on Medium: https://medium.com/@cryptobunny_51809/what-is-the-best-blockchain-for-rwa-tokenization-in-2026-68aa4bef1f86
- Binance Square cross-post: https://app.binance.com/uni-qr/cart/400874337777372
- Live pages: https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/ (Medium import page) and https://cryptobunny-dev.github.io/rayls-w7-rwa-2026/binance-square.html (Binance Square preview)
- `article-medium.md`, `sources-plain.txt`, `binance-square.md`: the write-ups
- `index.html`, `binance-square.html`: web versions


## Supplemental: BlackRock BUIDL on Arbitrum One (December 20, 2026, read-only)

A supplemental run added Arbitrum One as the sixth live chain (still 3 VMs). Results are in `raw/supplemental_checks.json` under `buidl_arbitrum` and are re-checked offline by `verify_supplemental.py`.

| Item | Result |
| --- | --- |
| Token | [`0xA6525Ae43eDCd03dC08E775774dCAbd3bb925872`](https://arbiscan.io/token/0xA6525Ae43eDCd03dC08E775774dCAbd3bb925872), from [BlackRock's official token addresses](https://www.blackrock.com/corporate/compliance/scams-and-fraud/blackrock-token-addresses) |
| RPC / chain id | `https://arb1.arbitrum.io/rpc` / 42161 |
| Pinned block | 534,994,729 (2026-12-20T06:45:42Z) |
| Name / symbol / decimals | BlackRock USD Institutional Digital Liquidity Fund / BUIDL / 6 |
| `totalSupply` | 12,677,029.38 BUIDL |
| Fresh wallet | `0xf695884c1f5da84b542cf6907cb5989c2b4617b3`, nonce 0, no code |
| Holder -> fresh wallet | reverts `Wallet not in registry service` |
| Passing control -> registered wallet | succeeds (`true`), 1,692,573 gas estimated |
| Who may read | unauthenticated `balanceOf` returned 12,673,084.01 BUIDL for one holder |
| Gas | 0.020032 gwei; ETH/USD $1,548.90 (Chainlink on Ethereum); BUIDL transfer about $0.0525; basic transfer about $0.000652 |

The article compares ZKsync Prividium with Canton and Rayls Private Networks from the Prividium docs only ([architecture overview](https://docs.zksync.io/zk-stack/prividium/overview), [data published to L1](https://docs.prividium.com/getting-started/introduction/data-on-l1)).

## Limits

`eth_call` and RPC reads show what a contract or mint enforces at one pinned block/slot; issuers can change modules, roles or proxy logic later. Not legal or investment advice. Each rerun uses a new random wallet and the latest blocks/slots, so supplies and fees move. Canton and ZKsync Prividium are covered in the article from primary docs, not by this script.
