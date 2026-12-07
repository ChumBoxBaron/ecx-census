# ECX participant census — 39 days after the fork

A count of who is actually on ECX: how many wallets have split ECX from their
bitcoin, how many accounts hold the wrapped token, and how thin the market
underneath them is. Read as a demand-side instrument, not a verdict on the
project.

**Read it:** https://chumboxbaron.github.io/ecx-census/

## What this is

Every figure in the one-pager, with the query that produced it, the validation
that supports it, and the way it could be wrong.

- **5,538** entities have split ECX from their bitcoin on the L1 (clustered from 11,330 addresses)
- **888** Solana accounts have ever held wECX · **152** hold at least one full ECX
- **26** accounts hold 96% of the supply; the top three hold 63%, one of them the pool
- **35** wallets traded in the last 24 hours; median trade **$15**
- **47%** of wECX supply is unaccounted for after the November wrap-server exploit (CLAIMED)

**Charts:** [charts.html](charts.html) — the claim base is one-and-done (99.1%),
count and value invert (3.3% of entities hold 91.3% of value), 152 full-coin
holders are 17% of accounts and 96% of supply, and the final week is 5.5%
organic claims against 72.5% custodian liquidation.

## What changed since 14 November

| Metric | 14 Nov | 7 Dec |
|---|---:|---:|
| L1 entities (ever) | 2,821 | 5,538 |
| wECX accounts (ever) | 845 | 888 |
| Hold ≥ 1 ECX | 164 | 152 |
| Dust (< 0.01) | 317 | 415 |
| wECX price | ~$46.88 | $19.79 |
| 24h volume | ~$389k | $17.0k |

Claims up, holders down. The like-for-like L1 comparison through 29 Nov is
2,821 → 3,720 (+32%); the final week added 1,799 entities and 1,835
transactions, a spike that is not distinguishable from replay harvesting.

## Sources

All public, read-only, no API keys:

- `explorer.ecash.com/api` — Esplora block, transaction and address endpoints
- Solana mainnet RPC — `getTokenSupply`, `getProgramAccounts`
- `api.geckoterminal.com` — pool trades and OHLCV
- `mempool.space/api` — Bitcoin txid checks and the unconfirmed mempool set

## Method in one paragraph

ECX copies Bitcoin's UTXO set, so any Bitcoin transaction spending an unsplit
coin is also valid on ECX — 99.3% of ECX's candidate transactions are Bitcoin's,
replayed. Every native count here first removes those: parse all 13,207 blocks,
track txids created since the fork, discard anything that also exists on
Bitcoin (confirmed or in the mempool), then cluster what remains by
common-input ownership.

## Live data

`live.json` is refreshed daily by a GitHub Action (`.github/workflows/refresh.yml`,
`refresh.py`). The page reads it on load and falls back to the static snapshot.
The heavy census — the chain scan and clustering — is a manual, reproducible
run, not a cron job.

## Corrections

If a query on the page returns something different from the number beside it, the
page is wrong. Open an issue or send a message — that is why the queries are
published rather than the conclusions.

*Figures read 7 December 2026. Counts drift as accounts open and close; the date
is part of the claim.*
