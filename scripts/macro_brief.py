#!/usr/bin/env python3
"""Reproducible CLI to fetch and print a live Macro-Pulse briefing."""
import json
import sys
import urllib.request

API_BASE = "https://an-omar-macro-pulse-api.moonlightlabs.workers.dev"


def fetch_json(path: str) -> dict:
    req = urllib.request.Request(
        f"{API_BASE}{path}",
        headers={"User-Agent": "macro-pulse-cli/1.1"},
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    brief = fetch_json("/v1/briefing")
    lv = brief.get("key_levels", {})
    rg = brief.get("regime", {})
    print(f"Macro-Pulse Briefing ({brief.get('timestamp_utc')})")
    print(f"Regime: {rg.get('risk_posture')} | {rg.get('volatility_regime')} | BTC/SPX 30d r={rg.get('btc_sp500_30d_corr')}")
    print(
        f"Levels: SPX={lv.get('sp500')} | VIX={lv.get('vix')} | 10Y={lv.get('us_10y_yield_pct')}% | "
        f"WTI=${lv.get('wti_crude_usd')} | Gold=${lv.get('gold_usd')} | BTC=${lv.get('btc_usd')} | EUR/USD={lv.get('eur_per_usd')}"
    )
    print(f"Summary: {brief.get('summary')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
