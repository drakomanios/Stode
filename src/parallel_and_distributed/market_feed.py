from dataclasses import dataclass
from datetime import date
from math import isfinite
from statistics import mean, stdev

import yfinance as yf
from yfinance.exceptions import YFPricesMissingError, YFTzMissingError

yf.config.debug.hide_exceptions = False


class MarketDataNotFound(Exception):
    pass


class MarketDataUnavailable(Exception):
    pass


@dataclass(frozen=True)
class MarketStatistics:
    symbol: str
    period: str
    first_date: date
    last_date: date
    observations: int
    latest_close: float
    mean_close: float
    min_close: float
    max_close: float
    period_return_pct: float | None
    mean_daily_return_pct: float | None
    daily_volatility_pct: float | None


def get_market_statistics(symbol: str, period: str) -> MarketStatistics:
    try:
        history = yf.Ticker(symbol).history(
            period=period, interval="1d", auto_adjust=True, actions=False, timeout=10
        )
    except (YFPricesMissingError, YFTzMissingError) as exc:
        raise MarketDataNotFound from exc
    except Exception as exc:
        raise MarketDataUnavailable from exc

    if history.empty:
        raise MarketDataNotFound
    if "Close" not in history:
        raise MarketDataUnavailable("Yahoo Finance returned no Close column")

    closes = history["Close"].dropna().sort_index()
    closes = closes[closes.map(isfinite)]
    if closes.empty:
        raise MarketDataNotFound

    prices = closes.tolist()
    daily_returns = [
        (current / previous - 1) * 100
        for previous, current in zip(prices, prices[1:])
        if previous != 0
    ]
    period_return = None
    if len(prices) >= 2 and prices[0] != 0:
        period_return = (prices[-1] / prices[0] - 1) * 100

    return MarketStatistics(
        symbol=symbol,
        period=period,
        first_date=closes.index[0].date(),
        last_date=closes.index[-1].date(),
        observations=len(prices),
        latest_close=prices[-1],
        mean_close=mean(prices),
        min_close=min(prices),
        max_close=max(prices),
        period_return_pct=period_return,
        mean_daily_return_pct=mean(daily_returns) if daily_returns else None,
        daily_volatility_pct=stdev(daily_returns) if len(daily_returns) >= 2 else None,
    )
