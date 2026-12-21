# Macro-Pulse

Live, keyless Macroeconomic, Markets, Energy & Crypto Open Data Intelligence.

- **Live Cloudflare Worker API**: `https://an-omar-macro-pulse-api.moonlightlabs.workers.dev`
- **Interactive Dashboard**: `https://themoonlightlabs.github.io/macro-pulse/`

## API Endpoints

- `GET /v1/snapshot` — Live normalized JSON across US Treasury yields & debt (Fiscal Data API), ECB FX (Frankfurter), equities/VIX/commodities/crypto (Yahoo Finance v8).
- `GET /v1/correlations` — 30-day rolling Pearson return correlations across BTC, S&P 500, WTI Crude, Gold, and US 10Y yields.
- `GET /v1/briefing` — Automated cross-asset regime classification (`risk_posture`, `volatility_regime`, `crypto_equity_coupling`) and key levels.

## Quick Verification

```bash
curl -s https://an-omar-macro-pulse-api.moonlightlabs.workers.dev/v1/briefing | jq .
```

## Reproducible Python CLI

```bash
python3 scripts/macro_brief.py
```

## License

MIT
