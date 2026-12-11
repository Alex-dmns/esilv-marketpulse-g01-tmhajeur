import pytest

from analytics import calculate_max_drawdown


def _prices(*closes):
    return [{"date": f"2024-01-{i + 1:02d}", "close": c} for i, c in enumerate(closes)]


def test_max_drawdown_known_value():
    assert calculate_max_drawdown(_prices(100, 120, 90, 110)) == pytest.approx(-25.0)


def test_max_drawdown_rising_series_is_zero():
    assert calculate_max_drawdown(_prices(100, 105, 110)) == 0.0


def test_max_drawdown_empty_raises():
    with pytest.raises(ValueError):
        calculate_max_drawdown([])
