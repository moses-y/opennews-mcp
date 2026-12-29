"""FastMCP application instance, lifespan, and knowledge resources."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from dataclasses import dataclass
from pathlib import Path

from mcp.server.fastmcp import FastMCP

from opennews_mcp.api_client import FreeNewsAPIClient, NewsAPIClient, NewsWSClient
from opennews_mcp.config import HAS_TOKEN

# Knowledge directory (project root / knowledge)
KNOWLEDGE_DIR = Path(__file__).resolve().parent.parent.parent / "knowledge"


@dataclass
class AppContext:
    """Shared application state available to all tools via ctx."""
    free_api: FreeNewsAPIClient
    api: NewsAPIClient | None = None
    ws: NewsWSClient | None = None


@asynccontextmanager
async def app_lifespan(server: FastMCP) -> AsyncIterator[AppContext]:
    """Manage the API client lifecycle."""
    free_api = FreeNewsAPIClient()
    api = NewsAPIClient() if HAS_TOKEN else None
    ws = NewsWSClient() if HAS_TOKEN else None
    try:
        yield AppContext(free_api=free_api, api=api, ws=ws)
    finally:
        await free_api.close()
        if api:
            await api.close()
        if ws:
            await ws.close()


# ---------- FastMCP instance ----------
_INSTRUCTIONS = """\
OpenNews MCP — Real-time crypto & financial news aggregator powered by 6551.io.

Aggregates 220+ data sources across 4 engine categories. Names below are exact, case-sensitive \
source codes; call get_news_sources for the full current list:
- NEWS (208 sources): Bloomberg, Reuters, FT, DJ (Dow Jones / WSJ), AP, AFP, CNBC, CNN, BBC, \
NYT, WaPo, Nikkei, Xinhua, jin10, CLS, Coindesk, Cointelegraph, The Block, Blockworks, Decrypt, \
DlNews, Twitter, X-Watch, Telegram, Weibo, Truth Social, The White House, Treasury, Federal \
Reserve, SEC Website, SEC Filing, ECB, PBoC, PRNewswire, GlobeNewswire, Business Wire, Nvidia, \
TSMC, OpenAI, Anthropic, and more.
- LISTING (9 sources): binance, coinbase, okx, bybit, upbit, bithumb, robinhood, hyperliquid, \
aster — new token listing announcements.
- MEME (1 source): twitter — meme coin social sentiment.
- MARKET (8 sources): price_change, funding_rate, funding_diff, liquidation, oi_change, \
smart_money, stock_deviation, option_flow — quantitative market signals.

US equity options tools (Max plan) cover unusual contracts, large trades and sweeps, implied \
volatility, skew, daily volume, and open interest changes.

All articles are AI-analyzed with impact score (0-100), trading signal (long/short/neutral), \
and bilingual summaries (EN/ZH).
"""

mcp = FastMCP(
    "opennews-6551",
    instructions=_INSTRUCTIONS,
    lifespan=app_lifespan,
    json_response=True,
)


# ---------- Knowledge resources ----------
def _read_knowledge(name: str) -> str:
    path = KNOWLEDGE_DIR / name
    if path.exists():
        return path.read_text(encoding="utf-8")
    return f"Knowledge file '{name}' not found."


@mcp.resource("knowledge://guide")
async def knowledge_guide() -> str:
    """Usage guide — tool workflows, search strategies, best practices."""
    return _read_knowledge("guide.md")
