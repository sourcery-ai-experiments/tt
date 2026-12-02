"""Export the trade history."""

import csv
from pathlib import Path

TRADE_FIELDS = ("timestamp", "symbol", "side", "quantity", "price")


def export_trades_csv(trades, path):
    """Write trades to a CSV file with a header row."""
    path = Path(path)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=TRADE_FIELDS)
        writer.writeheader()
        for trade in trades:
            writer.writerow({field: trade[field] for field in TRADE_FIELDS})
    return path


def is_large_trade(trade, threshold):
    """Whether a trade's notional value reaches the threshold."""
    return trade["quantity"] * trade["price"] >= threshold
