# Stode

Stode is a local FastAPI prototype for the CK903 market data and risk project. On each
statistics request, yfinance fetches historical daily prices for one Yahoo Finance symbol.
The API and market data logic live in separate modules in `src/parallel_and_distributed`.

## Run locally

With `uv` installed, run the following from the repository root. Fetching prices requires
an internet connection.

```powershell
uv sync --locked
uv run --locked parallel-and-distributed
```

Open the [interactive API docs](http://127.0.0.1:8000/docs) to try the endpoints.

| Endpoint | Response |
| --- | --- |
| `GET /health` | Confirms the API process is running. |
| `GET /market/AAPL/stats?period=1mo` | Latest, mean, minimum and maximum adjusted close, return over the period, mean daily return, and daily volatility. Also returns the date range and observation count. |
| `GET /var?confidence=0.95` | HTTP 501 with a JSON placeholder for Monte Carlo VaR. |

The market endpoint accepts periods `5d`, `1mo`, `3mo`, `6mo`, `1y`, and `2y`. For crypto,
try `BTC-USD`. Prices are in the symbol's quote currency. Returns are simple percentage
changes between available adjusted closes. Volatility is the sample standard deviation of
daily returns, expressed as a percentage and left unannualized. A statistic is `null` when
the available data is insufficient to calculate it.
