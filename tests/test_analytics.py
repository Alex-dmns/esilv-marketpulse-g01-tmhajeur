import pytest

from analytics import (
    align_series,
    calculate_average_close,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


def row(date, ticker, close):
    return {"date": date, "ticker": ticker, "close": close}


# Cas nominal
def test_align_series_keeps_only_common_dates():
    instrument = [row("2026-09-01", "AAPL", 101.0), row("2026-09-02", "AAPL", 102.0)]
    benchmark = [row("2026-09-01", "SP500", 6600.0), row("2026-09-03", "SP500", 6620.0)]

    aligned_instrument, aligned_benchmark = align_series(instrument, benchmark)

    assert [r["date"] for r in aligned_instrument] == ["2026-09-01"]
    assert [r["date"] for r in aligned_benchmark] == ["2026-09-01"]


# Valeur connue : (266.2 / 250 - 1) * 100 = 6.48
def test_calculate_period_return_known_value():
    prices = [row("2026-09-01", "AAPL", 250.0), row("2026-09-30", "AAPL", 266.2)]

    assert calculate_period_return(prices) == pytest.approx(6.48)


def test_calculate_average_close_returns_mean_of_closes():
    prices = [row("2026-09-01", "AAPL", 250.0), row("2026-09-02", "AAPL", 260.0)]

    assert calculate_average_close(prices) == pytest.approx(255.0)


# Valeur connue : 6.48 - 2.15 = 4.33 points
def test_calculate_relative_performance_known_value():
    assert calculate_relative_performance(6.48, 2.15) == pytest.approx(4.33)


# Cas nominal
def test_calculate_base_100_starts_at_100():
    prices = [row("2026-09-01", "AAPL", 250.0), row("2026-09-02", "AAPL", 255.0)]

    assert calculate_base_100(prices)[0]["value"] == pytest.approx(100.0)


# Cas limite : aucune date commune
def test_align_series_without_common_dates_returns_empty_lists():
    instrument = [row("2026-09-01", "AAPL", 101.0)]
    benchmark = [row("2026-09-02", "SP500", 6600.0)]

    assert align_series(instrument, benchmark) == ([], [])


# Cas limite : un seul jour de données, le rendement vaut 0
def test_calculate_period_return_single_row_is_zero():
    prices = [row("2026-09-01", "AAPL", 250.0)]

    assert calculate_period_return(prices) == 0


def test_calculate_period_return_empty_prices_raises_value_error():
    with pytest.raises(ValueError, match="at least one observation"):
        calculate_period_return([])
