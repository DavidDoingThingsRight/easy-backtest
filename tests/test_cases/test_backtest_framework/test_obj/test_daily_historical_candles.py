import pytest

from d_util import Candle
from d_util import DDate, DDateTime
from src.trading.trade_entities.HistoricalData import HistoricalCandles
from tests.utils.file_cmp_test_framework import output_test


@pytest.mark.usefixtures("output_test")
def test_daily_historical_candles_1():
    candles = [
        Candle(
            start_timestamp=DDateTime.create(2025, 2, 11, 9),
            end_timestamp=DDateTime.create(2025, 2, 11, 9),
            open=100.0,
            high=110.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2025, 2, 12, 9),
            end_timestamp=DDateTime.create(2025, 2, 12, 16),
            open=110.0,
            high=115.0,
            low=95.0,
            close=110.0,
            volume=1000000,
        ),
    ]
    daily_historical_candles = HistoricalCandles("AAPL", auto_load=False)
    daily_historical_candles.add_daily_candles(candles)

    print("Doing positive tests by accessing candles from valid dates")

    print("First candle:")
    print(daily_historical_candles.get_candle(DDate.create(2025, 2, 11)))

    print("Second candle:")
    print(daily_historical_candles.get_candle(DDate.create(2025, 2, 12)))

    print("Doing negative tests by accessing candles from invalid dates:")
    with pytest.raises(ValueError):
        print(daily_historical_candles.get_candle(DDate.create(2025, 2, 13)))


@pytest.mark.usefixtures("output_test")
def test_daily_historical_candles_2():
    candles = [
        Candle(
            start_timestamp=DDateTime.create(2025, 2, 11, 9),
            end_timestamp=DDateTime.create(2025, 2, 11, 9),
            open=100.0,
            high=110.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2025, 2, 12, 9),
            end_timestamp=DDateTime.create(2025, 2, 12, 16),
            open=110.0,
            high=115.0,
            low=95.0,
            close=110.0,
            volume=1000000,
        ),
    ]
    daily_historical_candles = HistoricalCandles("AAPL", auto_load=False)
    daily_historical_candles.add_daily_candles(candles)

    print("Test set_date_limit")
    print("Not setting date limit. I should be able to access both dates")
    print(daily_historical_candles.get_candle(DDate.create(2025, 2, 11)))
    print(daily_historical_candles.get_candle(DDate.create(2025, 2, 12)))

    print("Setting date limit to 2025-02-12. I should now be able to access the first one but not the second one")
    daily_historical_candles.set_date_limit(DDate.create(2025, 2, 12))
    print(daily_historical_candles.get_candle(DDate.create(2025, 2, 11)))
    with pytest.raises(ValueError):
        print(daily_historical_candles.get_candle(DDate.create(2025, 2, 12)))


@pytest.mark.usefixtures("output_test")
def test_daily_historical_candles_3():
    # test get k candles
    candles = [
        Candle(
            start_timestamp=DDateTime.create(2025, 2, 11, 9),
            end_timestamp=DDateTime.create(2025, 2, 11, 9),
            open=100.0,
            high=110.0,
            low=90.0,
            close=105.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2025, 2, 12, 9),
            end_timestamp=DDateTime.create(2025, 2, 12, 16),
            open=110.0,
            high=115.0,
            low=95.0,
            close=110.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2025, 2, 13, 9),
            end_timestamp=DDateTime.create(2025, 2, 13, 16),
            open=110.0,
            high=115.0,
            low=95.0,
            close=110.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2025, 2, 14, 9),
            end_timestamp=DDateTime.create(2025, 2, 14, 16),
            open=110.0,
            high=115.0,
            low=95.0,
            close=110.0,
            volume=1000000,
        ),
        Candle(
            start_timestamp=DDateTime.create(2025, 2, 17, 9),
            end_timestamp=DDateTime.create(2025, 2, 17, 16),
            open=110.0,
            high=115.0,
            low=95.0,
            close=110.0,
            volume=1000000,
        ),
    ]
    daily_historical_candles = HistoricalCandles("AAPL", auto_load=False)
    daily_historical_candles.add_daily_candles(candles)

    print("Test get_k_candles")
    print("Getting 2 candles starting 2025-02-15 (saturday)")
    print(daily_historical_candles.get_k_candles(DDate.create(2025, 2, 15), 2))

    print("Getting 2 candles starting 2025-02-14 (friday)")
    print(daily_historical_candles.get_k_candles(DDate.create(2025, 2, 14), 2))

    print("Getting 3 candles starting 2025-02-13")
    print(daily_historical_candles.get_k_candles(DDate.create(2025, 2, 13), 3))

    print("Getting 3 candles starting 2025-02-12 (but only have two candles)")
    print(daily_historical_candles.get_k_candles(DDate.create(2025, 2, 12), 3))

    print("Setting date limit to 2025-02-15")
    daily_historical_candles.set_date_limit(DDate.create(2025, 2, 15))
    print("Accessing 2025-02-15 should fail")
    with pytest.raises(ValueError):
        print(daily_historical_candles.get_k_candles(DDate.create(2025, 2, 15), 3))

    print("Accessing 2025-02-14 should work")
    print(daily_historical_candles.get_k_candles(DDate.create(2025, 2, 14), 2))

    print("Setting date limit to 2025-02-13")
    daily_historical_candles.set_date_limit(DDate.create(2025, 2, 13))
    print("Accessing 2025-02-14 should fail")
    with pytest.raises(ValueError):
        print(daily_historical_candles.get_k_candles(DDate.create(2025, 2, 14), 2))

    print("Accessing 2025-02-13 should fail")
    with pytest.raises(ValueError):
        print(daily_historical_candles.get_k_candles(DDate.create(2025, 2, 13), 2))

    print("Accessing 2025-02-12 should work")
    print(daily_historical_candles.get_k_candles(DDate.create(2025, 2, 12), 2))
