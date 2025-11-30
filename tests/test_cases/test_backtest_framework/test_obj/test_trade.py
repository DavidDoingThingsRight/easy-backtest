from d_util import DDateTime
from src.trading.trader_and_market.TradeAction import Trade, TradeEnum


def test_trade_1():
    trade = Trade(
        symbol="AAPL",
        action=TradeEnum.LONG,
        open_price=100.0,
        open_timestamp=DDateTime.create(2020, 1, 1, 9),
        close_price=200.0,
        close_timestamp=DDateTime.create(2020, 1, 1, 16),
    )
    assert trade.symbol == "AAPL"
    assert trade.action == TradeEnum.LONG
    assert trade.open_price == 100.0
    assert trade.open_timestamp == DDateTime.create(2020, 1, 1, 9)
    assert trade.close_price == 200.0
    assert trade.close_timestamp == DDateTime.create(2020, 1, 1, 16)
    assert trade.pnl_pct() == 100.0
    assert trade.days_hold() == 1


def test_trade_2():
    trade = Trade(
        symbol="AAPL",
        action=TradeEnum.LONG,
        open_price=100.0,
        open_timestamp=DDateTime.create(2020, 1, 1),
        close_price=10.0,
        close_timestamp=DDateTime.create(2020, 1, 3),
    )
    assert trade.pnl_pct() == -90.0
    assert trade.days_hold() == 3
