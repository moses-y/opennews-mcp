"""US equity options tools — unusual activity, flow, volatility, skew, and open interest."""

from typing import Any, Literal

import httpx
from mcp.server.fastmcp import Context

from opennews_mcp.app import mcp
from opennews_mcp.config import make_serializable, require_token

OptionType = Literal["", "call", "put"]
OIDirection = Literal["increase", "decrease"]
SkewDelta = Literal[10, 25]


def _clamp(value: int, low: int, high: int) -> int:
    return min(max(low, value), high)


def _http_error(error: httpx.HTTPStatusError) -> dict[str, object]:
    """Keep the API's own message: it names the invalid parameter or the missing plan."""
    message = ""
    try:
        body = error.response.json()
        if isinstance(body, dict):
            message = body.get("error") or ""
    except ValueError:
        pass
    return {
        "success": False,
        "status_code": error.response.status_code,
        "error": str(message) or str(error),
    }


async def _query(ctx: Context, endpoint: str, params: dict[str, Any]) -> dict:
    if (err := require_token()):
        return err
    api = ctx.request_context.lifespan_context.api
    # The API rejects unknown or empty parameters, so send only what was set.
    body = {key: value for key, value in params.items() if value is not None and value != ""}
    try:
        return make_serializable(await api.query_options(endpoint, body))
    except httpx.HTTPStatusError as e:
        return _http_error(e)
    except Exception as e:
        return {"success": False, "error": str(e) or repr(e)}


@mcp.tool()
async def get_unusual_option_contracts(
    ctx: Context,
    ticker: str = "",
    min_volume_oi_ratio: float = 1,
    min_premium: float | None = None,
    min_iv_change: float | None = None,
    date: str = "",
    limit: int = 20,
) -> dict:
    """Find US option contracts with unusual volume, premium, or IV change.

    Results are sorted by volume, highest first. Omit ticker to scan the whole
    market; that scan is dominated by short-dated SPY/QQQ-style contracts.
    Volume above open interest suggests new positions but does not prove it;
    confirm with get_option_oi_change on the next trading day.

    Requires a Max plan.

    Args:
        ticker: US symbol such as "MRNA" or "BRK.B". Weekly SPX contracts are under "SPXW".
        min_volume_oi_ratio: Minimum volume / open interest (default 1).
        min_premium: Minimum premium traded that day in USD (default 0 per ticker, 1000000 market-wide).
        min_iv_change: Minimum IV change from the previous day as a decimal; 0.1 means 10 points.
        date: Trading day in YYYY-MM-DD format (default: latest).
        limit: Maximum results (default 20, max 50).
    """
    return await _query(ctx, "unusual-contracts", {
        "ticker": ticker.strip(),
        "min_volume_oi_ratio": min_volume_oi_ratio,
        "min_premium": min_premium,
        "min_iv_change": min_iv_change,
        "date": date,
        "limit": _clamp(limit, 1, 50),
    })


@mcp.tool()
async def get_option_flow_alerts(
    ctx: Context,
    ticker: str = "",
    sweep_only: bool = False,
    min_premium: float | None = None,
    min_volume_oi_ratio: float | None = None,
    option_type: OptionType = "",
    newer_than: str = "",
    older_than: str = "",
    limit: int = 20,
) -> dict:
    """Get large-premium US option trades and sweeps.

    Ask-side or bid-side premium only shows which side was more aggressive. It
    does not establish a bullish or bearish view, especially for multi-leg trades.

    Requires a Max plan.

    Args:
        ticker: US symbol such as "NVDA"; omit to scan the whole market.
        sweep_only: Only return sweep orders.
        min_premium: Minimum premium in USD (default 100000 per ticker, 500000 market-wide).
        min_volume_oi_ratio: Minimum volume / open interest.
        option_type: "call" or "put"; empty returns both.
        newer_than: Start of the range, ISO-8601 date or time; UTC when no offset is given.
        older_than: End of the range, same format; must be later than newer_than.
        limit: Maximum results (default 20, max 50).
    """
    return await _query(ctx, "flow-alerts", {
        "ticker": ticker.strip(),
        "sweep_only": sweep_only,
        "min_premium": min_premium,
        "min_volume_oi_ratio": min_volume_oi_ratio,
        "type": option_type,
        "newer_than": newer_than,
        "older_than": older_than,
        "limit": _clamp(limit, 1, 50),
    })


@mcp.tool()
async def get_option_volatility(ticker: str, ctx: Context, history_days: int = 30) -> dict:
    """Get a US stock's implied volatility: current level, IV rank, term structure, and history.

    IV values are decimals (0.83 means 83%); iv_rank is 0-100. Recent history rows
    have a null realized volatility (rv) because it is not known yet; do not read it as 0.

    Requires a Max plan.

    Args:
        ticker: US symbol such as "TSLA".
        history_days: Trading days of history to return (default 30, max 250).
    """
    return await _query(ctx, "volatility", {
        "ticker": ticker.strip(),
        "history_days": _clamp(history_days, 1, 250),
    })


@mcp.tool()
async def get_option_skew(
    ticker: str,
    expiry: str,
    ctx: Context,
    delta: SkewDelta = 25,
    history_days: int = 30,
) -> dict:
    """Get the risk-reversal skew history of a US stock for one option expiry.

    This compares call and put IV at one delta; it is not a full strike-by-strike curve.
    An expiry that is not listed returns no data. Use the expiry values in
    term_structure from get_option_volatility.

    Requires a Max plan.

    Args:
        ticker: US symbol such as "AAPL".
        expiry: Option expiry in YYYY-MM-DD format.
        delta: 25 (default) or 10.
        history_days: Trading days of history to return (default 30, max 250).
    """
    return await _query(ctx, "skew", {
        "ticker": ticker.strip(),
        "expiry": expiry,
        "delta": delta,
        "history_days": _clamp(history_days, 1, 250),
    })


@mcp.tool()
async def get_option_summary(ticker: str, ctx: Context, days: int = 1) -> dict:
    """Get a US stock's daily call/put volume, open interest, premium, and volume vs. 30-day average.

    During market hours the day's volume is incomplete, so the 30-day ratios read low.

    Requires a Max plan.

    Args:
        ticker: US symbol such as "AMD".
        days: Trading days to return (default 1, max 30).
    """
    return await _query(ctx, "summary", {
        "ticker": ticker.strip(),
        "days": _clamp(days, 1, 30),
    })


@mcp.tool()
async def get_option_oi_change(
    ticker: str,
    ctx: Context,
    direction: OIDirection = "increase",
    limit: int = 20,
) -> dict:
    """Get the US option contracts whose open interest changed most since the previous trading day.

    Use this the day after unusual activity to check whether it became open positions.

    Requires a Max plan.

    Args:
        ticker: US symbol such as "MRNA".
        direction: "increase" (default) or "decrease".
        limit: Maximum results (default 20, max 50).
    """
    return await _query(ctx, "oi-change", {
        "ticker": ticker.strip(),
        "direction": direction,
        "limit": _clamp(limit, 1, 50),
    })
