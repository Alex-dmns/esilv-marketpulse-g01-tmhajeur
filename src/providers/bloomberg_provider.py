"""Bloomberg CSV provider — offline / sample data only."""

import csv
from pathlib import Path

SAMPLE_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "bloomberg_sample.csv"


def fetch_bloomberg(ticker: str, period: str = "1y", interval: str = "1d"):
    """Return rows [{"date", "ticker", "close"}, …] from a local CSV."""

    if not SAMPLE_PATH.exists():
        raise FileNotFoundError(f"Sample file not found: {SAMPLE_PATH}")

    rows: list[dict] = []
    with open(SAMPLE_PATH, newline="") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            if row.get("ticker", "").upper() == ticker.upper():
                rows.append(
                    {
                        "date": row["date"],
                        "ticker": ticker.upper(),
                        "close": float(row["close"]),
                    }
                )
    return rows
