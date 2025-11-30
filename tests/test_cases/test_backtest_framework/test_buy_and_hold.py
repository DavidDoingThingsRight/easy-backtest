import pytest

from src.trading import stock_analysis
from d_util import DDateTime, Candle
from tests.utils.file_cmp_test_framework import output_test


@pytest.mark.usefixtures("output_test")
def test_1():
    # test one candle, close > open
    all_candles = [Candle(start_timestamp=DDateTime.create(2020, 1, 1), end_timestamp=DDateTime.create(2020, 1, 1), open=1.0, high=5.0, low=0.5, close=4.0, volume=1.0)]

    print(stock_analysis.compute_daily_buy_and_hold(all_candles))


@pytest.mark.usefixtures("output_test")
def test_2():
    # test one candle, close < open
    all_candles = [Candle(start_timestamp=DDateTime.create(2020, 1, 1), end_timestamp=DDateTime.create(2020, 1, 1), open=100.0, high=200.0, low=5, close=10.0, volume=1.0)]

    print(stock_analysis.compute_daily_buy_and_hold(all_candles))


@pytest.mark.usefixtures("output_test")
def test_3():
    # test multiple candles
    all_candles = [
        Candle(start_timestamp=DDateTime.create(2020, 1, 1), end_timestamp=DDateTime.create(2020, 1, 1), open=100.0, high=200.0, low=5, close=10.0, volume=1.0),
        Candle(start_timestamp=DDateTime.create(2020, 1, 1), end_timestamp=DDateTime.create(2020, 1, 1), open=20.0, high=200.0, low=5, close=30.0, volume=1.0),
        Candle(start_timestamp=DDateTime.create(2020, 1, 1), end_timestamp=DDateTime.create(2020, 1, 1), open=10.0, high=200.0, low=5, close=90.0, volume=1.0),
    ]

    print(stock_analysis.compute_daily_buy_and_hold(all_candles))
