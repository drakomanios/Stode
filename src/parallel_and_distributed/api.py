import logging
from typing import Annotated, Literal

from fastapi import FastAPI, HTTPException, Path, Query

from .market_feed import (
    MarketDataNotFound,
    MarketDataUnavailable,
    MarketStatistics,
    get_market_statistics,
)

logger = logging.getLogger(__name__)
app = FastAPI(title="Stode", description="Historical market statistics and risk API")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get(
    "/market/{symbol}/stats",
    responses={
        404: {"description": "No price history"},
        502: {"description": "Market data provider unavailable"},
    },
)
def market_stats(
    symbol: Annotated[str, Path(min_length=1, max_length=32, pattern=r"^[A-Za-z0-9.^=_-]+$")],
    period: Literal["5d", "1mo", "3mo", "6mo", "1y", "2y"] = "1mo",
) -> MarketStatistics:
    try:
        return get_market_statistics(symbol.upper(), period)
    except MarketDataNotFound as exc:
        raise HTTPException(
            status_code=404, detail="No price history for that symbol and period."
        ) from exc
    except MarketDataUnavailable as exc:
        logger.warning("Failed to fetch market data for %s", symbol, exc_info=True)
        raise HTTPException(status_code=502, detail="Could not fetch data from Yahoo Finance.") from exc


@app.get("/var", status_code=501)
def risk_placeholder(
    confidence: Annotated[float, Query(gt=0, lt=1)] = 0.95,
) -> dict[str, str | float]:
    return {"status": "not_implemented", "method": "monte_carlo", "confidence": confidence}
