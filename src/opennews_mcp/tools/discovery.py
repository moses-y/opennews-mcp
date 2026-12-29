"""Discovery tools — list available financial market news sources and categories."""

from mcp.server.fastmcp import Context

from opennews_mcp.app import mcp
from opennews_mcp.config import require_token


@mcp.tool()
async def get_news_sources(ctx: Context) -> dict:
    """Get all available market news source categories and their metadata.

    This platform aggregates 220+ real-time data sources across 4 engine categories.
    Names below are exact, case-sensitive source codes.

    NEWS (208 sources): Bloomberg, Reuters, FT, DJ (Dow Jones / WSJ), AP, AFP, CNBC, CNN,
      BBC, NYT, WaPo, Nikkei, Xinhua, jin10, CLS, Coindesk, Cointelegraph, The Block,
      Blockworks, Decrypt, DlNews, Twitter, X-Watch, Telegram, Weibo, Truth Social, The
      White House, Treasury, Federal Reserve, SEC Website, SEC Filing, ECB, PBoC,
      PRNewswire, GlobeNewswire, Business Wire, Nvidia, TSMC, OpenAI, Anthropic, and more.
      Useful for crypto, U.S. equities, macro, semiconductors, AI infrastructure, supply
      chains, commodities, rates, policy, and market-moving social/news signals.

    LISTING (9 sources): binance, coinbase, okx, bybit, upbit, bithumb, robinhood,
      hyperliquid, aster — new token listing announcements from major exchanges.

    MEME (1 source): twitter — meme coin social sentiment tracking.

    MARKET (8 sources): price_change, funding_rate, funding_diff, liquidation, oi_change,
      smart_money, stock_deviation, option_flow — quantitative market anomaly signals.

    Returns a tree structure with all engine types and their sub-categories.
    Use this first to discover what sources are available before searching.
    """
    if (err := require_token()):
        return err
    api = ctx.request_context.lifespan_context.api

    try:
        result = await api.get_engine_tree()
        data = result.get("data", [])

        # Build a simplified summary
        sources = []
        for engine in data:
            categories = []
            for cat in engine.get("categories", []):
                categories.append({
                    "code": cat.get("code"),
                    "name": cat.get("name"),
                    "enName": cat.get("enName"),
                    "aiEnabled": cat.get("aiEnabled", False),
                })
            sources.append({
                "code": engine.get("code"),
                "name": engine.get("name"),
                "enName": engine.get("enName"),
                "category_count": len(categories),
                "categories": categories,
            })

        return {
            "success": True,
            "data": sources,
            "engine_count": len(sources),
        }
    except Exception as e:
        return {"success": False, "error": str(e) or repr(e)}


@mcp.tool()
async def list_news_types(ctx: Context) -> dict:
    """List all available market news type codes for filtering.

    Returns a flat list of news source codes that can be used with
    the newsType parameter in search_news.
    """
    if (err := require_token()):
        return err
    # See get_news_sources for the full 220+ source catalog.
    api = ctx.request_context.lifespan_context.api

    try:
        result = await api.get_engine_tree()
        data = result.get("data", [])

        types = []
        for engine in data:
            for cat in engine.get("categories", []):
                types.append({
                    "code": cat.get("code"),
                    "engineType": engine.get("code"),
                    "name": cat.get("enName") or cat.get("name"),
                })

        return {
            "success": True,
            "data": types,
            "count": len(types),
        }
    except Exception as e:
        return {"success": False, "error": str(e) or repr(e)}
