import pytest

from src.trading import stock_analysis
from d_util import DDateTime, Candle
from src.trading.trader_and_market.TradeAction import Trade, TradeEnum
from tests.utils.file_cmp_test_framework import output_test


@pytest.mark.usefixtures("output_test")
def test_1():
    # test one candle, no trade
    all_candles = [Candle(start_timestamp=DDateTime.create(2020, 1, 1), end_timestamp=DDateTime.create(2020, 1, 1), open=1.0, high=5.0, low=0.5, close=4.0, volume=1.0)]

    print(stock_analysis.compute_daily_portfolio(all_candles, []))


@pytest.mark.usefixtures("output_test")
def test_2():
    # test multiple candles, no trade
    all_candles = [
        Candle(start_timestamp=DDateTime.create(2020, 1, 1), end_timestamp=DDateTime.create(2020, 1, 1), open=100.0, high=200.0, low=5, close=10.0, volume=1.0),
        Candle(start_timestamp=DDateTime.create(2020, 1, 2), end_timestamp=DDateTime.create(2020, 1, 2), open=20.0, high=200.0, low=5, close=30.0, volume=1.0),
        Candle(start_timestamp=DDateTime.create(2020, 1, 3), end_timestamp=DDateTime.create(2020, 1, 3), open=10.0, high=200.0, low=5, close=90.0, volume=1.0),
    ]

    print(stock_analysis.compute_daily_portfolio(all_candles, []))


@pytest.mark.usefixtures("output_test")
def test_3():
    # test multiple candles, one trade
    all_candles = [
        Candle(start_timestamp=DDateTime.create(2020, 1, 1), end_timestamp=DDateTime.create(2020, 1, 1), open=100.0, high=200.0, low=5, close=10.0, volume=1.0),
        Candle(start_timestamp=DDateTime.create(2020, 1, 2), end_timestamp=DDateTime.create(2020, 1, 2), open=20.0, high=200.0, low=5, close=30.0, volume=1.0),
        Candle(start_timestamp=DDateTime.create(2020, 1, 3), end_timestamp=DDateTime.create(2020, 1, 3), open=10.0, high=200.0, low=5, close=90.0, volume=1.0),
    ]

    all_trades = [
        Trade(
            symbol="AAPL",
            action=TradeEnum.LONG,
            open_price=100.0,
            open_timestamp=DDateTime.create(2020, 1, 1, 9),
            close_price=10.0,
            close_timestamp=DDateTime.create(2020, 1, 1, 16),
        )
    ]

    print(stock_analysis.compute_daily_portfolio(all_candles, all_trades))


@pytest.mark.usefixtures("output_test")
def test_4():
    # test multiple candles, one trade.
    # Buy at close, sell at open
    all_candles = [
        Candle(start_timestamp=DDateTime.create(2020, 1, 1), end_timestamp=DDateTime.create(2020, 1, 1), open=100.0, high=200.0, low=5, close=10.0, volume=1.0),
        Candle(start_timestamp=DDateTime.create(2020, 1, 2), end_timestamp=DDateTime.create(2020, 1, 2), open=20.0, high=200.0, low=5, close=30.0, volume=1.0),
        Candle(start_timestamp=DDateTime.create(2020, 1, 3), end_timestamp=DDateTime.create(2020, 1, 3), open=10.0, high=200.0, low=5, close=90.0, volume=1.0),
    ]

    all_trades = [
        Trade(
            symbol="AAPL",
            action=TradeEnum.LONG,
            open_price=10.0,
            open_timestamp=DDateTime.create(2020, 1, 1, 16),
            close_price=20.0,
            close_timestamp=DDateTime.create(2020, 1, 2, 9),
        )
    ]

    print(stock_analysis.compute_daily_portfolio(all_candles, all_trades))


@pytest.mark.usefixtures("output_test")
def test_5():
    # test multiple candles, one trade.
    # Hold for more than one day
    all_candles = [
        Candle(start_timestamp=DDateTime.create(2020, 1, 1), end_timestamp=DDateTime.create(2020, 1, 1), open=100.0, high=200.0, low=5, close=10.0, volume=1.0),
        Candle(start_timestamp=DDateTime.create(2020, 1, 2), end_timestamp=DDateTime.create(2020, 1, 2), open=20.0, high=200.0, low=5, close=30.0, volume=1.0),
        Candle(start_timestamp=DDateTime.create(2020, 1, 3), end_timestamp=DDateTime.create(2020, 1, 3), open=50.0, high=200.0, low=5, close=60.0, volume=1.0),
        Candle(start_timestamp=DDateTime.create(2020, 1, 4), end_timestamp=DDateTime.create(2020, 1, 4), open=20.0, high=200.0, low=5, close=80.0, volume=1.0),
        Candle(start_timestamp=DDateTime.create(2020, 1, 5), end_timestamp=DDateTime.create(2020, 1, 5), open=10.0, high=200.0, low=5, close=90.0, volume=1.0),
    ]

    all_trades = [
        Trade(
            symbol="AAPL",
            action=TradeEnum.LONG,
            open_price=20.0,
            open_timestamp=DDateTime.create(2020, 1, 2, 9),
            close_price=20.0,
            close_timestamp=DDateTime.create(2020, 1, 4, 9),
        )
    ]

    print(stock_analysis.compute_daily_portfolio(all_candles, all_trades))


@pytest.mark.usefixtures("output_test")
def test_6():
    # test multiple trades on one day
    all_candles = [
        Candle(start_timestamp=DDateTime.create(2020, 1, 1), end_timestamp=DDateTime.create(2020, 1, 1), open=100.0, high=200.0, low=5, close=10.0, volume=1.0),
        Candle(start_timestamp=DDateTime.create(2020, 1, 2), end_timestamp=DDateTime.create(2020, 1, 2), open=20.0, high=200.0, low=5, close=30.0, volume=1.0),
        Candle(start_timestamp=DDateTime.create(2020, 1, 3), end_timestamp=DDateTime.create(2020, 1, 3), open=50.0, high=200.0, low=5, close=60.0, volume=1.0),
        Candle(start_timestamp=DDateTime.create(2020, 1, 4), end_timestamp=DDateTime.create(2020, 1, 4), open=20.0, high=200.0, low=5, close=70.0, volume=1.0),
        Candle(start_timestamp=DDateTime.create(2020, 1, 5), end_timestamp=DDateTime.create(2020, 1, 5), open=10.0, high=200.0, low=5, close=90.0, volume=1.0),
    ]

    all_trades = [
        Trade(
            symbol="AAPL",
            action=TradeEnum.LONG,
            open_price=20.0,
            open_timestamp=DDateTime.create(2020, 1, 2, 9),
            close_price=30.0,
            close_timestamp=DDateTime.create(2020, 1, 2, 10),
        ),
        Trade(
            symbol="AAPL",
            action=TradeEnum.LONG,
            open_price=50.0,
            open_timestamp=DDateTime.create(2020, 1, 2, 12),
            close_price=10.0,
            close_timestamp=DDateTime.create(2020, 1, 2, 13),
        ),
        Trade(
            symbol="AAPL",
            action=TradeEnum.LONG,
            open_price=50.0,
            open_timestamp=DDateTime.create(2020, 1, 4, 20),
            close_price=90.0,
            close_timestamp=DDateTime.create(2020, 1, 5, 13),
        ),
    ]

    print(stock_analysis.compute_daily_portfolio(all_candles, all_trades))
