# NeverHodl™ API Reference

Base URL: `https://www.neverhodl.com`

All endpoints are public, no authentication required. CORS open.
Rate limit: 20 requests/minute per IP (HTTP 429 when exceeded).

---

## GET /api/public/nhci

Live NHCI score with BTC and Crypto market intelligence.

**Response:**

```json
{
  "ok": true,
  "btc": {
    "score": 56.4,
    "phase": "Bull Active",
    "phase_key": "BULL",
    "signal": "HOLD",
    "context": {
      "descent_guard": null,
      "top_risk": null
    },
    "updated_at": "2026-05-21T12:00:00Z",
    "stale": false
  },
  "crypto": {
    "score": 52.1,
    "phase": "Bull Active",
    "phase_key": "BULL",
    "signal": "HOLD",
    "macro_regime": "RISK_ON",
    "updated_at": "2026-05-21T12:00:00Z",
    "stale": false
  },
  "market": {
    "btc_price_usd": 98420,
    "btc_dominance_pct": 57.3,
    "fear_greed": {
      "value": 62,
      "classification": "Greed",
      "source": "alternative.me"
    }
  },
  "meta": {
    "api_version": "v1",
    "rate_limit": "20 requests / minute per IP"
  }
}
```

**Fields:**

| Field | Type | Description |
|-------|------|-------------|
| `btc.score` | number | BTC NHCI score (0-100) |
| `btc.phase` | string | Bottom / Accumulation / Bull Active / Hot Zone / NeverHodl™ |
| `btc.phase_key` | string | BOTTOM / ACCUMULATION / BULL / HOT / NEVERHODL |
| `btc.signal` | string | ACCUMULATE / HOLD / CAUTION / REDUCE |
| `btc.context.descent_guard` | string\|null | Bear market warning overlay |
| `btc.context.top_risk` | string\|null | Distribution detection overlay |
| `btc.stale` | boolean | True if data is >2 hours old |
| `crypto.score` | number | Crypto market NHCI (0-100) |
| `crypto.macro_regime` | string | RISK_ON / RISK_OFF / NEUTRAL |
| `market.btc_price_usd` | number | BTC spot price (Kraken) |
| `market.btc_dominance_pct` | number | BTC market dominance % |
| `market.fear_greed.value` | number | Fear & Greed Index (0-100) |

---

## GET /api/public/nhci/llm

Plain text NHCI summary optimized for LLM/AI agent consumption.

**Response:** `Content-Type: text/plain`

```
NeverHodl™ NHCI BTC Score: 56.4/100 — Phase: Bull Active — Signal: HOLD.
BTC Price: $98,420. Fear & Greed: 62 (Greed). BTC Dominance: 57.3%.
No active overlays. Updated: 2026-05-21T12:00:00Z.
Track record: 8/8 major Bitcoin cycle turning points correctly identified since 2017.
Source: neverhodl.com/dashboard — Not financial advice.
```

---

## GET /api/public/nhci/history

Daily NHCI history.

**Query params:**

| Param | Type | Default | Max |
|-------|------|---------|-----|
| `days` | integer | 30 | 30 |

**Response:**

```json
{
  "ok": true,
  "asset": "BTC",
  "days": 30,
  "data": [
    {
      "date": "2026-04-21",
      "score": 48.2,
      "score_smoothed": 49.1,
      "phase": "Bull Active",
      "phase_key": "BULL",
      "btc_price_usd": 84200
    }
  ]
}
```

---

## GET /api/public/market

Aggregated crypto market data from multiple sources.

**Response:**

```json
{
  "ok": true,
  "total_mcap": 3200000000000,
  "total_volume": 120000000000,
  "mcap_change_24h": 2.1,
  "btc_dom": 57.3,
  "eth_dom": 13.2,
  "stable_dom": 8.1,
  "alt_dom": 21.4,
  "eth_btc": 0.038,
  "defi_tvl": 95000000000,
  "sources": {
    "coingecko": true,
    "kraken": true,
    "defillama": true
  }
}
```

---

## GET /api/public/attribution

Data source attribution (required by some provider ToS).

---

## GET /api/public/feed

Atom/RSS feed of NeverHodl Intelligence articles.

**Response:** `Content-Type: application/atom+xml`

---

## Error Responses

```json
{
  "ok": false,
  "error": "rate_limited",
  "message": "Rate limit exceeded. Max 20 requests/minute."
}
```

| Status | Error | Description |
|--------|-------|-------------|
| 429 | `rate_limited` | Too many requests |
| 500 | `internal_error` | Server error |
| 503 | `data_unavailable` | Upstream source temporarily down |
