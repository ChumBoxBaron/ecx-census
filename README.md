# ECX participant census — 15 days after the fork

A count of who is actually on ECX: how many entities split ECX from their bitcoin,
how many accounts hold the wrapped token, and how thin the market underneath them is.

**Read it:** https://YOUR-USERNAME.github.io/ecx-census/

## What this is

Every figure in the one-pager, with the query that produced it, the validation that
supports it, and the way it could be wrong.

- **2,821** entities split ECX from their bitcoin on the L1 (clustered from 4,692 addresses)
- **845** Solana accounts have ever held wECX · **164** hold at least one full ECX
- **24** accounts hold 95% of the supply
- **Two** wallets made 34% of the last 300 trades, holding about 1 ECX between them

## Sources

All public, read-only, no API keys:

- `explorer.ecash.com/api` — Esplora block, transaction and address endpoints
- Solana mainnet RPC — `getTokenSupply`, `getProgramAccounts`, `getTokenAccountsByOwner`
- `api.geckoterminal.com` — pool trades and OHLCV
- `mempool.space/api` — Bitcoin txid checks

## Method in one paragraph

ECX copies Bitcoin's UTXO set, so any Bitcoin transaction spending an unsplit coin is
also valid on ECX — 99.2% of ECX's transactions are Bitcoin's, replayed. Every native
count here first removes those: parse all 10,482 blocks, track txids created since the
fork, discard anything that also exists on Bitcoin, then cluster what remains by
common-input ownership.

## Corrections

If a query on the page returns something different from the number beside it, the page
is wrong. Open an issue or send a message — that is why the queries are published rather
than the conclusions.

*Figures read 14 November 2026. Counts drift as accounts open and close; the date is
part of the claim.*
