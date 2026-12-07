#!/usr/bin/env python3
"""Write live.json for the census page. Stdlib only; safe for a daily cron.

Reads public endpoints only:
  - explorer.ecash.com  (ECX tip)
  - Solana mainnet RPC  (wECX supply, non-zero token accounts)
  - GeckoTerminal       (price, liquidity, 24h volume and trade counts)
"""
import argparse
import base64
import json
import time
import urllib.request

UA = {"User-Agent": "ecx-census-live/1.0"}
MINT = "6ombVv3YMs9qpx1QkycD9XW8HKSfv7vGrCFX3cxCYMVY"
POOL = "7T4xAj1ENEuPckhWqz6nJP9ZkvDnFpVF7nLbUAvSwm43"
FORK = 973_728
FORK_TS = "2026-10-29T18:59:55Z"


def get(url, timeout=30):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())


def post(url, payload, timeout=60):
    body = json.dumps(payload).encode()
    req = urllib.request.Request(url, data=body,
        headers={**UA, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())


def main(out):
    data = {"read_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "fork_height": FORK, "fork_time_utc": FORK_TS}
    try:
        data["ecx_tip"] = int(get("https://explorer.ecash.com/api/blocks/tip/height"))
        data["blocks_since_fork"] = data["ecx_tip"] - FORK
    except Exception as e:
        data["ecx_tip_error"] = str(e)
    try:
        s = post("https://api.mainnet-beta.solana.com", {
            "jsonrpc": "2.0", "id": 1, "method": "getTokenSupply",
            "params": [MINT]})["result"]["value"]
        data["wecx_supply"] = s["uiAmount"]
    except Exception as e:
        data["wecx_supply_error"] = str(e)
    try:
        g = get(f"https://api.geckoterminal.com/api/v2/networks/solana/pools/{POOL}")
        a = g["data"]["attributes"]
        data["market"] = {
            "price_usd": float(a["base_token_price_usd"]),
            "liquidity_usd": float(a["reserve_in_usd"]),
            "volume_24h_usd": float(a["volume_usd"]["h24"]),
            "change_24h_pct": float(a["price_change_percentage"]["h24"]),
            "txns_24h": a["transactions"]["h24"],
        }
    except Exception as e:
        data["market_error"] = str(e)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)
    print(json.dumps(data, indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="dist/github-pages/live.json")
    main(ap.parse_args().out)
