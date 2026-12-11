import pytest

from main import fetch_market_prices, filter_prices, normalize_price_row

RAW_ROW = {
    "date": "2024-01-02",
    "ticker": "AAPL",
    "open": "185.5",
    "high": "188.4",
    "low": "183.9",
    "close": "185.6",
    "volume": "82488700",
}


def test_normalize_price_row_converts_types():
    row = normalize_price_row(RAW_ROW)
    assert row["close"] == pytest.approx(185.6)
    assert row["volume"] == 82488700
    assert isinstance(row["volume"], int)


def test_filter_prices_keeps_only_requested_ticker():
    prices = [
        {"date": "2024-01-02", "ticker": "AAPL"},
        {"date": "2024-01-02", "ticker": "SP500"},
        {"date": "2024-01-03", "ticker": "AAPL"},
    ]
    result = filter_prices(prices, "AAPL")
    assert [row["date"] for row in result] == ["2024-01-02", "2024-01-03"]


def test_filter_prices_empty_input():
    assert filter_prices([], "AAPL") == []


def test_fetch_market_prices_unknown_provider_raises():
    with pytest.raises(ValueError):
        fetch_market_prices("unknown", {"ticker": "AAPL"}, {"ticker": "SP500"})


@pytest.mark.parametrize("ticker, expected", [("AAPL", 2), ("SP500", 1), ("MSFT", 0)])
def test_filter_prices_counts(ticker, expected):
    prices = [{"ticker": "AAPL"}, {"ticker": "SP500"}, {"ticker": "AAPL"}]
    assert len(filter_prices(prices, ticker)) == expected
