"""Yahoo Finance provider — live data via yfinance."""

import yfinance as yf


INTERVAL_MAP = {
    "1d": "1d",
    "1wk": "1wk",
    "1mo": "1mo",
}


def fetch_yahoo(ticker: str, period: str = "1y", interval: str = "1d"):
    """Return rows [{"date", "ticker", "close"}, …] from Yahoo Finance."""

    yf_interval = INTERVAL_MAP.get(interval)
    if yf_interval is None:
        raise ValueError(f"Unsupported interval: {interval}")

    data = yf.download(ticker, period=period, interval=yf_interval, progress=False)

    if data.empty:
        return []

    rows: list[dict] = []
    for date, row in data.iterrows():
        rows.append(
            {
                "date": str(date.date()),
                "ticker": ticker.upper(),
                "close": round(float(row["Close"]), 4),
            }
        )
    return rows
