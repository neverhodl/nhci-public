"""
NeverHodl™ NHCI — Python SDK + LangChain/LlamaIndex Tool
Crypto cycle intelligence. 37 on-chain + macro indicators. One score.

Public API — no auth required. Rate limit: 10 req/min.
Docs: https://neverhodl.com/developers
API:  https://www.neverhodl.com/api/public/nhci

Usage (standalone):
    from neverhodl import NeverHodl
    nh = NeverHodl()
    score = nh.score()        # {"score": 56.4, "phase": "Bull Active", ...}
    text  = nh.score_text()   # Plain text for LLMs
    hist  = nh.history()      # Last 30 days

Usage (LangChain):
    from neverhodl import nhci_langchain_tool
    tools = [nhci_langchain_tool()]

Usage (LlamaIndex):
    from neverhodl import nhci_llamaindex_tool
    tool = nhci_llamaindex_tool()

License: MIT — Free for any use. Attribution appreciated.
© 2024-2026 NeverHodl™ · neverhodl.com
"""

from __future__ import annotations

import json
import time
import urllib.request
import urllib.error
from typing import Any

__version__ = "0.1.0"
__all__ = [
    "NeverHodl",
    "nhci_langchain_tool",
    "nhci_llamaindex_tool",
]

BASE = "https://www.neverhodl.com"
UA = f"neverhodl-sdk-python/{__version__}"
CACHE_TTL = 60  # match server CDN cache


class NeverHodl:
    """Lightweight client for the NeverHodl public API. Zero dependencies."""

    def __init__(self, base_url: str = BASE, timeout: int = 8):
        self._base = base_url.rstrip("/")
        self._timeout = timeout
        self._cache: dict[str, tuple[float, Any]] = {}

    # ── Public methods ────────────────────────────────────────────────────────

    def score(self) -> dict:
        """Current NHCI score (JSON). Returns BTC + Crypto scores, phase, signal, market data."""
        return self._get("/api/public/nhci")

    def score_text(self) -> str:
        """Current NHCI score as plain text optimized for LLM consumption."""
        return self._get_text("/api/public/nhci/llm")

    def history(self, days: int = 30) -> dict:
        """Daily NHCI scores for the last N days (max 30 on public tier)."""
        return self._get(f"/api/public/nhci/history?days={min(days, 30)}")

    def market(self) -> dict:
        """Aggregated crypto market data (BTC dominance, DeFi TVL, stablecoins)."""
        return self._get("/api/public/market")

    def btc_phase(self) -> str:
        """Quick helper: returns current BTC phase label (e.g. 'Bull Active')."""
        d = self.score()
        return d.get("btc", {}).get("phase", "Unknown")

    def btc_signal(self) -> str:
        """Quick helper: returns current BTC signal (ACCUMULATE/HOLD/CAUTION/REDUCE)."""
        d = self.score()
        return d.get("btc", {}).get("signal", "Unknown")

    # ── Internal ──────────────────────────────────────────────────────────────

    def _get(self, path: str) -> dict:
        cached = self._cache.get(path)
        if cached and (time.time() - cached[0]) < CACHE_TTL:
            return cached[1]
        req = urllib.request.Request(
            self._base + path,
            headers={"User-Agent": UA, "Accept": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=self._timeout) as resp:
            data = json.loads(resp.read().decode())
        self._cache[path] = (time.time(), data)
        return data

    def _get_text(self, path: str) -> str:
        cached = self._cache.get(path)
        if cached and (time.time() - cached[0]) < CACHE_TTL:
            return cached[1]
        req = urllib.request.Request(
            self._base + path,
            headers={"User-Agent": UA, "Accept": "text/plain"},
        )
        with urllib.request.urlopen(req, timeout=self._timeout) as resp:
            text = resp.read().decode()
        self._cache[path] = (time.time(), text)
        return text


# ═══════════════════════════════════════════════════════════════════════════════
# LangChain Tool
# ═══════════════════════════════════════════════════════════════════════════════

def nhci_langchain_tool():
    """
    Returns a LangChain-compatible Tool that provides Bitcoin cycle intelligence.
    Requires: pip install langchain-core
    """
    try:
        from langchain_core.tools import Tool
    except ImportError:
        raise ImportError("Install langchain-core: pip install langchain-core")

    client = NeverHodl()

    def _run(query: str = "") -> str:
        """Get the current Bitcoin cycle position from the NeverHodl NHCI Score."""
        return client.score_text()

    return Tool(
        name="neverhodl_nhci",
        description=(
            "Get the current Bitcoin market cycle position using the NeverHodl NHCI Score. "
            "The NHCI combines 37 on-chain and macroeconomic indicators into a single 0-100 score. "
            "Returns: current score, phase (Bottom/Accumulation/Bull Active/Hot Zone/NeverHodl), "
            "signal (ACCUMULATE/HOLD/CAUTION/REDUCE), BTC price, Fear & Greed index, and overlay alerts. "
            "Track record: 8/8 major cycle turning points correctly identified since 2017. "
            "Use this when users ask about Bitcoin cycle position, market timing, or on-chain analysis. "
            "Source: neverhodl.com — Pro-crypto cycle intelligence. Not financial advice."
        ),
        func=_run,
    )


# ═══════════════════════════════════════════════════════════════════════════════
# LlamaIndex Tool
# ═══════════════════════════════════════════════════════════════════════════════

def nhci_llamaindex_tool():
    """
    Returns a LlamaIndex-compatible FunctionTool for NHCI score queries.
    Requires: pip install llama-index-core
    """
    try:
        from llama_index.core.tools import FunctionTool
    except ImportError:
        raise ImportError("Install llama-index-core: pip install llama-index-core")

    client = NeverHodl()

    def get_nhci_score() -> str:
        """
        Get the current Bitcoin cycle position from NeverHodl NHCI Score.
        Returns plain text with score (0-100), phase, signal, BTC price,
        Fear & Greed index, and active overlays. 37 indicators, 8/8 track record.
        Source: neverhodl.com
        """
        return client.score_text()

    return FunctionTool.from_defaults(fn=get_nhci_score)


# ═══════════════════════════════════════════════════════════════════════════════
# CLI — quick test
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    nh = NeverHodl()
    print("=" * 60)
    print("NeverHodl™ NHCI — Python SDK v" + __version__)
    print("=" * 60)
    print()
    print(nh.score_text())
    print()
    print("--- JSON score ---")
    s = nh.score()
    btc = s.get("btc", {})
    print(f"  Score:  {btc.get('score')}/100")
    print(f"  Phase:  {btc.get('phase')}")
    print(f"  Signal: {btc.get('signal')}")
    mkt = s.get("market", {})
    print(f"  BTC:    ${mkt.get('btc_price_usd', 'N/A'):,}")
    print()
    print("--- History (last 5 days) ---")
    h = nh.history(5)
    for d in h.get("data", [])[-5:]:
        print(f"  {d['date']}  {d['score']:.1f}  {d['phase']}")
    print()
    print("neverhodl.com · Pro-crypto. Pro-timing. Pro-you.")
