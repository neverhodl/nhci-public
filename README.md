# NeverHodl™ NHCI — Public API & SDK

**Bitcoin cycle intelligence. 37 indicators. One score.**

The NHCI (NeverHodl Crypto Intelligence) combines 37 on-chain, macroeconomic, and technical indicators into a single 0–100 score that tracks where Bitcoin sits in its market cycle.

**Track record:** 8/8 major Bitcoin cycle turning points correctly identified since 2017.

---

## Quick Start

### JavaScript / Node.js

```javascript
const res = await fetch('https://www.neverhodl.com/api/public/nhci');
const { btc } = await res.json();

console.log(`NHCI Score: ${btc.score}/100`);
console.log(`Phase: ${btc.phase}`);
console.log(`Signal: ${btc.signal}`);
```

### Python

```python
from neverhodl import NeverHodl

nh = NeverHodl()
score = nh.score()
print(f"NHCI: {score['btc']['score']}/100 — {score['btc']['phase']}")
```

### cURL

```bash
curl -s https://www.neverhodl.com/api/public/nhci | jq '.btc | {score, phase, signal}'
```

### For LLMs / AI Agents

```bash
curl -s https://www.neverhodl.com/api/public/nhci/llm
```

Returns plain text optimized for AI consumption — no JSON parsing needed.

---

## NHCI Scale

| Score | Phase | What it means |
|-------|-------|---------------|
| 0–35 | **BOTTOM** | Historical accumulation zone. Maximum opportunity. |
| 35–45 | **ACCUMULATION** | Early cycle recovery. Smart money entering. |
| 45–65 | **BULL ACTIVE** | Confirmed uptrend. Momentum building. |
| 65–75 | **HOT ZONE** | Elevated risk. Euphoria indicators rising. |
| 75–100 | **NEVERHODL™** | Exit zone. Institutional distribution detected. |

### Signals

| Signal | Meaning |
|--------|---------|
| `ACCUMULATE` | Score < 35. Historically optimal entry zone. |
| `HOLD` | Score 35–65. Trend intact, maintain position. |
| `CAUTION` | Score 65–75. Reduce exposure, tighten stops. |
| `REDUCE` | Score > 75. Active distribution. Protect capital. |

---

## API Endpoints

All endpoints are **free**, **no authentication required**, and **CORS-open**.

| Endpoint | Description | Cache |
|----------|-------------|-------|
| `GET /api/public/nhci` | Live NHCI score (JSON) | 60s |
| `GET /api/public/nhci/llm` | Plain text for AI/LLM agents | 300s |
| `GET /api/public/nhci/history?days=30` | Daily history (max 30 days) | 1h |
| `GET /api/public/market` | Aggregated crypto market data | 60s |
| `GET /api/public/attribution` | Data source attributions | 1h |
| `GET /api/public/feed` | Atom/RSS feed of articles | 1h |

**Rate limit:** 20 requests/minute per IP.

**Base URL:** `https://www.neverhodl.com`

See [docs/API.md](docs/API.md) for full response schemas.

---

## Python SDK

Zero dependencies. Works with Python 3.8+.

```bash
pip install neverhodl
# or just copy sdk/python/neverhodl.py into your project
```

```python
from neverhodl import NeverHodl

nh = NeverHodl()
nh.score()          # Full JSON response
nh.score_text()     # Plain text (for LLMs)
nh.history(30)      # Last 30 days
nh.market()         # Market data
nh.btc_phase()      # "Bull Active"
nh.btc_signal()     # "HOLD"
```

### LangChain Integration

```python
from neverhodl import nhci_langchain_tool

tools = [nhci_langchain_tool()]
# Use with any LangChain agent
```

### LlamaIndex Integration

```python
from neverhodl import nhci_llamaindex_tool

tool = nhci_llamaindex_tool()
# Use with any LlamaIndex agent
```

---

## Embed Widget

Add the NHCI score to your website with 2 lines:

```html
<div id="nhci-widget"></div>
<script src="https://www.neverhodl.com/widgets/nhci-badge.js"></script>
```

---

## What NHCI Tracks (37 Indicators)

| Category | Indicators | Weight |
|----------|-----------|--------|
| On-chain | MVRV Z-Score, NUPL, SOPR, Puell Multiple, aSOPR, Reserve Risk, Thermocap Ratio | High |
| Macro | M2 Global, VIX, DXY, Fed Funds Rate, PBOC Balance | Medium |
| Momentum | RSI, MACD, Funding Rate, Open Interest, Long/Short Ratio | Medium |
| Sentiment | Fear & Greed Index, Social Volume, Google Trends | Low-Medium |
| Network | Active Addresses, Hash Rate, Difficulty Ribbon | Medium |
| Valuation | Stock-to-Flow Deviation, Realized Cap, RHODL Ratio | High |

> The exact formula, weights, and calculation methodology are proprietary and not disclosed.

---

## Data Sources

NHCI aggregates data from trusted public sources:

- **CoinGecko** — Price, dominance, market cap
- **Kraken** — BTC/USD spot price (primary)
- **Alternative.me** — Fear & Greed Index
- **DeFiLlama** — DeFi TVL, chain metrics
- **FRED (Federal Reserve)** — M2, VIX, Fed Funds Rate
- **Glassnode** — On-chain metrics (via public endpoints)

See [attribution endpoint](https://www.neverhodl.com/api/public/attribution) for full list.

---

## License

- **SDK & examples:** MIT — free for any use
- **API:** Free public tier, no auth required
- **NHCI Score & methodology:** Proprietary — &copy; 2024-2026 NeverHodl™

---

## Links

- **Website:** [neverhodl.com](https://www.neverhodl.com)
- **Dashboard:** [neverhodl.com/dashboard](https://www.neverhodl.com/dashboard)
- **Developer Docs:** [neverhodl.com/developers](https://www.neverhodl.com/developers)
- **Intelligence Hub:** [neverhodl.com/intelligence](https://www.neverhodl.com/intelligence)
- **Telegram:** [@NeverHodlHQ](https://t.me/NeverHodlHQ)
- **X:** [@NeverHodlHQ](https://x.com/NeverHodlHQ)

---

*NeverHodl™ — Pro-crypto. Pro-timing. Pro-you.*
*Not financial advice. Always do your own research.*
