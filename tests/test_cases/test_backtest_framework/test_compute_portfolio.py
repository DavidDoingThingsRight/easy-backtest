import pandas as pd
import pytest

from src.trading import stock_analysis
from d_util import DDateTime, Candle
from src.trading.trader_and_market.TradeAction import Trade, TradeEnum
from tests.utils.file_cmp_test_framework import output_test


@pytest.mark.usefixtures("output_test")
def test_1():
    # No trades
    candles = [
        Candle(
            start_timestamp=DDateTime.create(2020, 1, 1, 9),
            end_timestamp=DDateTime.create(2020, 1, 1, 16),
            open=100.0,
            high=110.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2020, 1, 2, 9),
            end_timestamp=DDateTime.create(2020, 1, 2, 16),
            open=110.0,
            high=115.0,
            low=95.0,
            close=110.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2020, 1, 3, 9),
            end_timestamp=DDateTime.create(2020, 1, 3, 16),
            open=110.0,
            high=120.0,
            low=100.0,
            close=115.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2020, 1, 4, 9),
            end_timestamp=DDateTime.create(2020, 1, 4, 16),
            open=115.0,
            high=125.0,
            low=90.0,
            close=100.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2020, 1, 5, 9),
            end_timestamp=DDateTime.create(2020, 1, 5, 16),
            open=100.0,
            high=110.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
    ]
    trades = []

    with pd.option_context("display.max_columns", None):
        print(stock_analysis.compute_portfolio_stats(candles, trades))


@pytest.mark.usefixtures("output_test")
def test_2():
    # 1 trade
    candles = [
        Candle(
            start_timestamp=DDateTime.create(2020, 1, 1, 9),
            end_timestamp=DDateTime.create(2020, 1, 1, 16),
            open=100.0,
            high=110.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2020, 1, 2, 9),
            end_timestamp=DDateTime.create(2020, 1, 2, 16),
            open=110.0,
            high=115.0,
            low=95.0,
            close=110.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2020, 1, 3, 9),
            end_timestamp=DDateTime.create(2020, 1, 3, 16),
            open=110.0,
            high=120.0,
            low=100.0,
            close=115.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2020, 1, 4, 9),
            end_timestamp=DDateTime.create(2020, 1, 4, 16),
            open=115.0,
            high=125.0,
            low=90.0,
            close=100.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2020, 1, 5, 9),
            end_timestamp=DDateTime.create(2020, 1, 5, 16),
            open=100.0,
            high=110.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
    ]
    trades = [
        Trade(
            symbol="AAPL",
            action=TradeEnum.LONG,
            open_price=100.0,
            open_timestamp=DDateTime.create(2020, 1, 1, 9),
            close_price=110.0,
            close_timestamp=DDateTime.create(2020, 1, 3, 9),
        )
    ]

    with pd.option_context("display.max_columns", None):
        print(stock_analysis.compute_portfolio_stats(candles, trades))


@pytest.mark.usefixtures("output_test")
def test_3():
    # 1 winning trade and 1 losing trade
    candles = [
        Candle(
            start_timestamp=DDateTime.create(2020, 1, 1, 9),
            end_timestamp=DDateTime.create(2020, 1, 1, 16),
            open=100.0,
            high=110.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2020, 1, 2, 9),
            end_timestamp=DDateTime.create(2020, 1, 2, 16),
            open=110.0,
            high=115.0,
            low=95.0,
            close=110.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2020, 1, 3, 9),
            end_timestamp=DDateTime.create(2020, 1, 3, 16),
            open=110.0,
            high=120.0,
            low=100.0,
            close=115.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2020, 1, 4, 9),
            end_timestamp=DDateTime.create(2020, 1, 4, 16),
            open=115.0,
            high=125.0,
            low=90.0,
            close=100.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2020, 1, 5, 9),
            end_timestamp=DDateTime.create(2020, 1, 5, 16),
            open=100.0,
            high=110.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
    ]
    trades = [
        Trade(
            symbol="AAPL",
            action=TradeEnum.LONG,
            open_price=100.0,
            open_timestamp=DDateTime.create(2020, 1, 1, 9),
            close_price=110.0,
            close_timestamp=DDateTime.create(2020, 1, 3, 9),
        ),
        Trade(
            symbol="AAPL",
            action=TradeEnum.LONG,
            open_price=115.0,
            open_timestamp=DDateTime.create(2020, 1, 4, 9),
            close_price=90.0,
            close_timestamp=DDateTime.create(2020, 1, 4, 16),
        ),
    ]

    with pd.option_context("display.max_columns", None):
        print(stock_analysis.compute_portfolio_stats(candles, trades))


@pytest.mark.usefixtures("output_test")
def test_4():
    # TODO: this test result needs to be fixed in the future.
    #   we need to remove the first nan
    # test with offset
    candles = [
        Candle(
            start_timestamp=DDateTime.create(2020, 1, 1, 9),
            end_timestamp=DDateTime.create(2020, 1, 1, 16),
            open=100.0,
            high=110.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2020, 1, 2, 9),
            end_timestamp=DDateTime.create(2020, 1, 2, 16),
            open=110.0,
            high=130.0,
            low=95.0,
            close=120.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2020, 1, 3, 9),
            end_timestamp=DDateTime.create(2020, 1, 3, 16),
            open=110.0,
            high=120.0,
            low=100.0,
            close=115.0,
            volume=1000000,
        ),
    ]
    trades = [
        Trade(
            symbol="AAPL",
            action=TradeEnum.LONG,
            open_price=110.0,
            open_timestamp=DDateTime.create(2020, 1, 2, 9),
            close_price=115.0,
            close_timestamp=DDateTime.create(2020, 1, 2, 10),
        )
    ]

    with pd.option_context("display.max_columns", None):
        print("No offset:")
        print(stock_analysis.compute_portfolio_stats(candles, trades))
        print("")

        print("Offset = 1:")
        print(stock_analysis.compute_portfolio_stats(candles, trades, offset=1))
        print("")
