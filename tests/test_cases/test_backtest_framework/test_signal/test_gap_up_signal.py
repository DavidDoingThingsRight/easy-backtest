import pytest

from d_util import DDateTime, Candle
from src.trading.trade_entities.HistoricalData import HistoricalCandles
from src.trading.trade_signals.BaseTradeSignal import SignalActivation
from src.trading.trade_signals.GapUpSignal import GapUpSignal
from tests.utils.file_cmp_test_framework import output_test


@pytest.mark.usefixtures("output_test")
def test_gap_up_signal_1():
    # 6 candles monday - next tuesday (thursday off)
    # nothing activated
    candles = [
        Candle(
            start_timestamp=DDateTime.create(2025, 1, 6, 9),
            end_timestamp=DDateTime.create(2025, 1, 6, 16),
            open=100.0,
            high=110.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2025, 1, 7, 9),
            end_timestamp=DDateTime.create(2025, 1, 7, 16),
            open=110.0,
            high=115.0,
            low=95.0,
            close=110.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2025, 1, 8, 9),
            end_timestamp=DDateTime.create(2025, 1, 8, 16),
            open=110.0,
            high=120.0,
            low=100.0,
            close=115.0,
            volume=1000000,
        ),
        # market closed on thursday, national day of mourning for Jimmy Carter
        Candle(
            start_timestamp=DDateTime.create(2025, 1, 10, 9),
            end_timestamp=DDateTime.create(2025, 1, 10, 16),
            open=100.0,
            high=110.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2025, 1, 13, 9),
            end_timestamp=DDateTime.create(2025, 1, 13, 16),
            open=100.0,
            high=110.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2025, 1, 14, 9),
            end_timestamp=DDateTime.create(2025, 1, 14, 16),
            open=100.0,
            high=110.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
    ]

    symbol = "AAPL"

    daily_historical_candles = HistoricalCandles(symbol, auto_load=False)
    daily_historical_candles.add_daily_candles(candles)

    signal = GapUpSignal(symbol, daily_historical_candles, 0.05)

    for candle in candles:
        signal_activation = signal.get_activation(candle.start_timestamp, candle.open)
        print(f"Signal activation: {signal_activation}")
        if signal_activation == SignalActivation.DAY:
            signal_value = signal.on_day_start(candle)
            print(f"Signal value: {signal_value}")


@pytest.mark.usefixtures("output_test")
def test_gap_up_signal_2():
    # 6 candles monday - next tuesday (thursday off)
    # gap-up every day
    candles = [
        Candle(
            start_timestamp=DDateTime.create(2025, 1, 6, 9),
            end_timestamp=DDateTime.create(2025, 1, 6, 16),
            open=100.0,
            high=110.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2025, 1, 7, 9),
            end_timestamp=DDateTime.create(2025, 1, 7, 16),
            open=111.0,
            high=115.0,
            low=95.0,
            close=110.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2025, 1, 8, 9),
            end_timestamp=DDateTime.create(2025, 1, 8, 16),
            open=116.0,
            high=120.0,
            low=100.0,
            close=115.0,
            volume=1000000,
        ),
        # market closed on thursday, national day of mourning for Jimmy Carter
        Candle(
            start_timestamp=DDateTime.create(2025, 1, 10, 9),
            end_timestamp=DDateTime.create(2025, 1, 10, 16),
            open=121.0,
            high=210.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2025, 1, 13, 9),
            end_timestamp=DDateTime.create(2025, 1, 13, 16),
            open=120.0,
            high=200.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2025, 1, 14, 9),
            end_timestamp=DDateTime.create(2025, 1, 14, 16),
            open=1000.0,
            high=1100.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
    ]

    symbol = "AAPL"

    daily_historical_candles = HistoricalCandles(symbol, auto_load=False)
    daily_historical_candles.add_daily_candles(candles)

    signal = GapUpSignal(symbol, daily_historical_candles, 0.05)

    for candle in candles:
        signal_activation = signal.get_activation(candle.start_timestamp, candle.open)
        print(f"Signal activation: {signal_activation}")
        if signal_activation == SignalActivation.DAY:
            signal_value = signal.on_day_start(candle)
            print(f"Signal value: {signal_value}")


@pytest.mark.usefixtures("output_test")
def test_gap_up_signal_3():
    # 6 candles monday - next tuesday (thursday off)
    # 10% gap-up param
    candles = [
        Candle(
            start_timestamp=DDateTime.create(2025, 1, 6, 9),
            end_timestamp=DDateTime.create(2025, 1, 6, 16),
            open=100.0,
            high=110.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2025, 1, 7, 9),
            end_timestamp=DDateTime.create(2025, 1, 7, 16),
            open=111.0,
            high=115.0,
            low=95.0,
            close=110.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2025, 1, 8, 9),
            end_timestamp=DDateTime.create(2025, 1, 8, 16),
            open=116.0,
            high=120.0,
            low=100.0,
            close=115.0,
            volume=1000000,
        ),
        # market closed on thursday, national day of mourning for Jimmy Carter
        Candle(
            start_timestamp=DDateTime.create(2025, 1, 10, 9),
            end_timestamp=DDateTime.create(2025, 1, 10, 16),
            open=150.0,
            high=210.0,
            low=90.0,
            close=115.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2025, 1, 13, 9),
            end_timestamp=DDateTime.create(2025, 1, 13, 16),
            open=120.0,
            high=200.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2025, 1, 14, 9),
            end_timestamp=DDateTime.create(2025, 1, 14, 16),
            open=1000.0,
            high=1100.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
    ]

    symbol = "AAPL"

    daily_historical_candles = HistoricalCandles(symbol, auto_load=False)
    daily_historical_candles.add_daily_candles(candles)

    signal = GapUpSignal(symbol, daily_historical_candles, 0.1)

    for candle in candles:
        signal_activation = signal.get_activation(candle.start_timestamp, candle.open)
        print(f"Signal activation: {signal_activation}")
        if signal_activation == SignalActivation.DAY:
            signal_value = signal.on_day_start(candle)
            print(f"Signal value: {signal_value}")
