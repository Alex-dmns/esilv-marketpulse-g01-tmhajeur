import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


def test_calculate_period_return_returns_percentage():
    prices = [{"close": 100}, {"close": 110}]

    assert calculate_period_return(prices) == pytest.approx(10)


def test_calculate_base_100_normalizes_float_values():
    prices = [
        {"date": "2026-01-01", "ticker": "ABC", "close": 80},
        {"date": "2026-01-02", "ticker": "ABC", "close": 100},
    ]

    result = calculate_base_100(prices)

    assert [row["value"] for row in result] == pytest.approx([100, 125])


def test_align_series_keeps_sorted_common_dates():
    instrument = [
        {"date": "2026-01-02", "close": 110},
        {"date": "2026-01-01", "close": 100},
    ]
    benchmark = [
        {"date": "2026-01-03", "close": 210},
        {"date": "2026-01-02", "close": 200},
    ]

    aligned_instrument, aligned_benchmark = align_series(instrument, benchmark)

    assert [row["date"] for row in aligned_instrument] == ["2026-01-02"]
    assert [row["close"] for row in aligned_benchmark] == [200]


def test_align_series_returns_empty_series_without_common_dates():
    instrument = [{"date": "2026-01-01", "close": 100}]
    benchmark = [{"date": "2026-01-02", "close": 200}]

    assert align_series(instrument, benchmark) == ([], [])


def test_calculate_relative_performance_subtracts_returns():
    assert calculate_relative_performance(12.5, 8.25) == pytest.approx(4.25)
