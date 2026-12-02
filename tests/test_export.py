from tt.export import export_trades_csv


def test_export_trades_csv(tmp_path):
    trades = [
        {"timestamp": "2026-01-01T00:00:00Z", "symbol": "BTC", "side": "buy", "quantity": 1, "price": 100},
    ]
    path = export_trades_csv(trades, tmp_path / "trades.csv")
    assert path.read_text().splitlines()[0] == "timestamp,symbol,side,quantity,price"
