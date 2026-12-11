import pytest

from analytics import (
    align_series,
    calculate_average_close,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


def test_period_return_nominal():
    prices = [
        {"date": "2024-01-01", "ticker": "AAPL", "close": 100.0},
        {"date": "2024-01-02", "ticker": "AAPL", "close": 110.0},
    ]
    result = calculate_period_return(prices)
    assert result == pytest.approx(10.0)


def test_base_100_starts_at_100():
    prices = [
        {"date": "2024-01-01", "ticker": "AAPL", "close": 50.0},
        {"date": "2024-01-02", "ticker": "AAPL", "close": 75.0},
    ]
    result = calculate_base_100(prices)
    assert result[0]["value"] == 100.0
    assert result[1]["value"] == pytest.approx(150.0)


def test_relative_performance_zero():
    result = calculate_relative_performance(5.0, 5.0)
    assert result == 0.0


def test_align_no_common_dates():
    inst = [{"date": "2024-01-01", "ticker": "AAPL", "close": 100.0}]
    bench = [{"date": "2024-01-02", "ticker": "SPX", "close": 200.0}]
    aligned_inst, aligned_bench = align_series(inst, bench)
    assert aligned_inst == []
    assert aligned_bench == []


def test_average_close_known_value():
    prices = [
        {"date": "2024-01-01", "ticker": "AAPL", "close": 100.0},
        {"date": "2024-01-02", "ticker": "AAPL", "close": 110.0},
        {"date": "2024-01-03", "ticker": "AAPL", "close": 120.0},
    ]
    assert calculate_average_close(prices) == pytest.approx(110.0)


def test_period_return_empty_raises():
    with pytest.raises(ValueError):
        calculate_period_return([])
