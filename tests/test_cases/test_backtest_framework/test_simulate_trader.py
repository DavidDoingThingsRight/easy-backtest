import pytest

from d_util import DDateTime, Candle
from src.trading.trader_and_market.Market import BacktestMarket
from src.trading.trader_and_market.Trader import BacktestTrader
from tests.utils.file_cmp_test_framework import output_test

# dry run the market and trader to make sure they perform as expected


@pytest.mark.usefixtures("output_test")
def test_trader_1():
    symbol = "AAPL"
    market = BacktestMarket()

    trader = BacktestTrader(market)

    # open a long position
    market.update(DDateTime.create(2021, 1, 1), 100.0)
    trader.long(symbol)

    # close the long position on the next day
    market.update(DDateTime.create(2021, 1, 2), 90.0)
    trader.close_long(symbol)

    print(trader.trades(symbol))


@pytest.mark.usefixtures("output_test")
def test_trader_2():
    symbol = "AAPL"
    market = BacktestMarket()

    trader = BacktestTrader(market)

    # open a long position
    market.update(DDateTime.create(2021, 1, 1, 9), 100.0)
    trader.long(symbol)

    # close the long position on the next day
    market.update(DDateTime.create(2021, 1, 2, 9), 90.0)
    trader.close_long(symbol)

    # open and close more than once in the same day
    market.update(DDateTime.create(2021, 1, 3, 9), 110.0)
    trader.long(symbol)
    market.update(DDateTime.create(2021, 1, 3, 10), 100.0)
    trader.close_long(symbol)

    market.update(DDateTime.create(2021, 1, 3, 11), 120.0)
    trader.long(symbol)
    market.update(DDateTime.create(2021, 1, 3, 12), 50.0)
    trader.close_long(symbol)

    print(trader.trades(symbol))


@pytest.mark.usefixtures("output_test")
def test_trader_3():
    symbol = "AAPL"
    market = BacktestMarket()

    # empty trader
    trader = BacktestTrader(market)
    print(trader.position(symbol))
    print(trader.trades(symbol))


def test_trader_negative_1():
    symbol = "AAPL"
    market = BacktestMarket()

    trader = BacktestTrader(market)

    # close_long without opening any position
    market.update(DDateTime.create(2021, 1, 1, 9), 100.0)
    with pytest.raises(AssertionError):
        trader.close_long(symbol)


@pytest.mark.usefixtures("output_test")
def test_trader_negative_2():
    symbol = "AAPL"
    market = BacktestMarket()

    trader = BacktestTrader(market)

    # buy twice without closing
    market.update(DDateTime.create(2021, 1, 1, 9), 100.0)
    trader.long(symbol)
    market.update(DDateTime.create(2021, 1, 1, 10), 110.0)
    with pytest.raises(AssertionError):
        trader.long(symbol)


@pytest.mark.usefixtures("output_test")
def test_trader_stop_1():
    symbol = "AAPL"
    market = BacktestMarket()
    trader = BacktestTrader(market)

    # open a long position
    market.update(DDateTime.create(2021, 1, 1), 100.0)
    trader.long(symbol)

    # No stop loss. No auto trade should take place
    wide_candle = Candle(
        start_timestamp=DDateTime.create(2021, 1, 2),
        end_timestamp=DDateTime.create(2021, 1, 2),
        open=100.0,
        high=1000.0,
        low=1.0,
        close=110.0,
        volume=10000,
    )
    trader.execute_auto_trades(symbol, wide_candle, False)
    print("Position:")
    print(trader.position(symbol))
    print("Trades:")
    print(trader.trades(symbol))


@pytest.mark.usefixtures("output_test")
def test_trader_stop_2():
    symbol = "AAPL"
    market = BacktestMarket()
    trader = BacktestTrader(market)

    # open a long position
    market.update(DDateTime.create(2021, 1, 1), 100.0)
    trader.long(symbol)

    # Set stop loss
    # We should not see any trades if candle hasn't reached below the stop loss
    trader.set_stop_loss(symbol, 80.0)
    narrow_candle = Candle(
        start_timestamp=DDateTime.create(2021, 1, 3),
        end_timestamp=DDateTime.create(2021, 1, 3),
        open=100.0,
        high=120.0,
        low=90.0,
        close=110.0,
        volume=10000,
    )
    trader.execute_auto_trades(symbol, narrow_candle, False)
    print("Entire candle is higher than stop loss. No trade should take place")
    print("Position:")
    print(trader.position(symbol))
    print("Trades:")
    print(trader.trades(symbol))
    print("")

    # When the candle does go below the stop loss, our position should be closed
    wide_candle = Candle(
        start_timestamp=DDateTime.create(2021, 1, 4),
        end_timestamp=DDateTime.create(2021, 1, 4),
        open=100.0,
        high=1000.0,
        low=1.0,
        close=110.0,
        volume=10000,
    )
    trader.execute_auto_trades(symbol, wide_candle, False)
    print("Candle's low is lower than stop loss. Trade should take place")
    print("Position:")
    print(trader.position(symbol))
    print("Trades:")
    print(trader.trades(symbol))
    print("")

    # after stop loss is triggered, it should be cleared and shouldn't affect trade
    market.update(DDateTime.create(2021, 1, 5), 100.0)
    wide_candle_2 = Candle(
        start_timestamp=DDateTime.create(2021, 1, 5),
        end_timestamp=DDateTime.create(2021, 1, 5),
        open=100.0,
        high=1000.0,
        low=1.0,
        close=110.0,
        volume=10000,
    )
    trader.long(symbol)
    trader.execute_auto_trades(symbol, wide_candle_2, False)
    print("Stop loss for previous trade should not apply to this trade")
    print("Position:")
    print(trader.position(symbol))
    print("Trades:")
    print(trader.trades(symbol))
    print("")


@pytest.mark.usefixtures("output_test")
def test_trader_stop_3():
    # if there is a gap-down, we should sell at market open because we can't trade at exactly stop loss
    symbol = "AAPL"
    market = BacktestMarket()
    trader = BacktestTrader(market)

    # open a long position
    market.update(DDateTime.create(2021, 1, 1), 100.0)
    trader.long(symbol)

    trader.set_stop_loss(symbol, 80.0)
    low_candle = Candle(
        start_timestamp=DDateTime.create(2021, 1, 3),
        end_timestamp=DDateTime.create(2021, 1, 3),
        open=30.0,
        high=120.0,
        low=10.0,
        close=110.0,
        volume=10000,
    )
    trader.execute_auto_trades(symbol, low_candle, False)
    print("Position:")
    print(trader.position(symbol))
    print("Trades:")
    print(trader.trades(symbol))
    pass


@pytest.mark.usefixtures("output_test")
def test_trader_stop_4():
    # when start of candle is true, we are only interested in the open price
    symbol = "AAPL"
    market = BacktestMarket()
    trader = BacktestTrader(market)

    # open a long position
    market.update(DDateTime.create(2021, 1, 1), 100.0)
    trader.long(symbol)

    trader.set_stop_loss(symbol, 80.0)

    wide_candle = Candle(
        start_timestamp=DDateTime.create(2021, 1, 2),
        end_timestamp=DDateTime.create(2021, 1, 2),
        open=100.0,
        high=1000.0,
        low=1.0,
        close=110.0,
        volume=10000,
    )
    trader.execute_auto_trades(symbol, wide_candle, True)
    print("When start_of_candle is true, we are only interested in Open price. Lower low is ignored")
    print("Position:")
    print(trader.position(symbol))
    print("Trades:")
    print(trader.trades(symbol))
    print("")

    low_candle = Candle(
        start_timestamp=DDateTime.create(2021, 1, 3),
        end_timestamp=DDateTime.create(2021, 1, 3),
        open=30.0,
        high=120.0,
        low=10.0,
        close=110.0,
        volume=10000,
    )
    trader.execute_auto_trades(symbol, low_candle, True)
    print("When start_of_candle is true, we are only interested in Open price. Lower Open Price is not ignored")
    print("Position:")
    print(trader.position(symbol))
    print("Trades:")
    print(trader.trades(symbol))
    print("")


@pytest.mark.usefixtures("output_test")
def test_trader_stop_5():
    # when I sell the stock, stop loss should be cleared and should not affect next trade
    symbol = "AAPL"
    market = BacktestMarket()
    trader = BacktestTrader(market)

    # open a long position
    market.update(DDateTime.create(2021, 1, 1), 100.0)
    trader.long(symbol)

    trader.set_stop_loss(symbol, 80.0)

    market.update(DDateTime.create(2021, 1, 2), 110.0)
    trader.close_long(symbol)
    print("Status after closing the long position")
    print("Position:")
    print(trader.position(symbol))
    print("Trades:")
    print(trader.trades(symbol))
    print("")

    market.update(DDateTime.create(2021, 1, 3), 100.0)
    trader.long(symbol)

    wide_candle = Candle(
        start_timestamp=DDateTime.create(2021, 1, 4),
        end_timestamp=DDateTime.create(2021, 1, 4),
        open=100.0,
        high=1000.0,
        low=1.0,
        close=110.0,
        volume=10000,
    )
    trader.execute_auto_trades(symbol, wide_candle, False)
    print("Stop loss for previous position should not close this new position")
    print("Position:")
    print(trader.position(symbol))
    print("Trades:")
    print(trader.trades(symbol))
    print("")


@pytest.mark.usefixtures("output_test")
def test_trader_take_profit_1():
    symbol = "AAPL"
    market = BacktestMarket()
    trader = BacktestTrader(market)

    # open a long position
    market.update(DDateTime.create(2021, 1, 1), 100.0)
    trader.long(symbol)

    # No take profit loss. No auto trade should take place
    wide_candle = Candle(
        start_timestamp=DDateTime.create(2021, 1, 2),
        end_timestamp=DDateTime.create(2021, 1, 2),
        open=100.0,
        high=1000.0,
        low=1.0,
        close=110.0,
        volume=10000,
    )
    trader.execute_auto_trades(symbol, wide_candle, False)
    print("Position:")
    print(trader.position(symbol))
    print("Trades:")
    print(trader.trades(symbol))


@pytest.mark.usefixtures("output_test")
def test_trader_take_profit_2():
    symbol = "AAPL"
    market = BacktestMarket()
    trader = BacktestTrader(market)

    # open a long position
    market.update(DDateTime.create(2021, 1, 1), 100.0)
    trader.long(symbol)

    # Set take profit
    # We should not see any trades if candle hasn't reached above the take profit
    trader.set_take_profit(symbol, 200.0)
    narrow_candle = Candle(
        start_timestamp=DDateTime.create(2021, 1, 3),
        end_timestamp=DDateTime.create(2021, 1, 3),
        open=100.0,
        high=120.0,
        low=90.0,
        close=110.0,
        volume=10000,
    )
    trader.execute_auto_trades(symbol, narrow_candle, False)
    print("Entire candle is lower than take profit. No trade should take place")
    print("Position:")
    print(trader.position(symbol))
    print("Trades:")
    print(trader.trades(symbol))
    print("")

    # When the candle does go above the take profit, our position should be closed
    wide_candle = Candle(
        start_timestamp=DDateTime.create(2021, 1, 4),
        end_timestamp=DDateTime.create(2021, 1, 4),
        open=100.0,
        high=1000.0,
        low=1.0,
        close=110.0,
        volume=10000,
    )
    trader.execute_auto_trades(symbol, wide_candle, False)
    print("Candle's high is higher than take profit. Trade should take place")
    print("Position:")
    print(trader.position(symbol))
    print("Trades:")
    print(trader.trades(symbol))
    print("")

    # after take profit is triggered, it should be cleared and shouldn't affect trade
    market.update(DDateTime.create(2021, 1, 5), 100.0)
    wide_candle_2 = Candle(
        start_timestamp=DDateTime.create(2021, 1, 5),
        end_timestamp=DDateTime.create(2021, 1, 5),
        open=100.0,
        high=1000.0,
        low=1.0,
        close=110.0,
        volume=10000,
    )
    trader.long(symbol)
    trader.execute_auto_trades(symbol, wide_candle_2, False)
    print("Take profit for previous trade should not apply to this trade")
    print("Position:")
    print(trader.position(symbol))
    print("Trades:")
    print(trader.trades(symbol))
    print("")


@pytest.mark.usefixtures("output_test")
def test_trader_take_profit_3():
    # if there is a gap-up, we should sell at market open because we can't trade at exactly take profit
    symbol = "AAPL"
    market = BacktestMarket()
    trader = BacktestTrader(market)

    # open a long position
    market.update(DDateTime.create(2021, 1, 1), 100.0)
    trader.long(symbol)

    trader.set_take_profit(symbol, 120.0)
    low_candle = Candle(
        start_timestamp=DDateTime.create(2021, 1, 3),
        end_timestamp=DDateTime.create(2021, 1, 3),
        open=300.0,
        high=500.0,
        low=10.0,
        close=110.0,
        volume=10000,
    )
    trader.execute_auto_trades(symbol, low_candle, False)
    print("Position:")
    print(trader.position(symbol))
    print("Trades:")
    print(trader.trades(symbol))
    pass


@pytest.mark.usefixtures("output_test")
def test_trader_take_profit_4():
    # when start of candle is true, we are only interested in the open price
    symbol = "AAPL"
    market = BacktestMarket()
    trader = BacktestTrader(market)

    # open a long position
    market.update(DDateTime.create(2021, 1, 1), 100.0)
    trader.long(symbol)

    trader.set_take_profit(symbol, 200.0)

    wide_candle = Candle(
        start_timestamp=DDateTime.create(2021, 1, 2),
        end_timestamp=DDateTime.create(2021, 1, 2),
        open=100.0,
        high=1000.0,
        low=1.0,
        close=110.0,
        volume=10000,
    )
    trader.execute_auto_trades(symbol, wide_candle, True)
    print("When start_of_candle is true, we are only interested in Open price. Higher high is ignored")
    print("Position:")
    print(trader.position(symbol))
    print("Trades:")
    print(trader.trades(symbol))
    print("")

    low_candle = Candle(
        start_timestamp=DDateTime.create(2021, 1, 3),
        end_timestamp=DDateTime.create(2021, 1, 3),
        open=300.0,
        high=500.0,
        low=10.0,
        close=110.0,
        volume=10000,
    )
    trader.execute_auto_trades(symbol, low_candle, True)
    print("When start_of_candle is true, we are only interested in Open price. Higher Open Price is not ignored")
    print("Position:")
    print(trader.position(symbol))
    print("Trades:")
    print(trader.trades(symbol))
    print("")


@pytest.mark.usefixtures("output_test")
def test_trader_take_profit_5():
    # when I sell the stock, take profit should be cleared and should not affect next trade
    symbol = "AAPL"
    market = BacktestMarket()
    trader = BacktestTrader(market)

    # open a long position
    market.update(DDateTime.create(2021, 1, 1), 100.0)
    trader.long(symbol)

    trader.set_take_profit(symbol, 200.0)

    market.update(DDateTime.create(2021, 1, 2), 110.0)
    trader.close_long(symbol)
    print("Status after closing the long position")
    print("Position:")
    print(trader.position(symbol))
    print("Trades:")
    print(trader.trades(symbol))
    print("")

    market.update(DDateTime.create(2021, 1, 3), 100.0)
    trader.long(symbol)

    wide_candle = Candle(
        start_timestamp=DDateTime.create(2021, 1, 4),
        end_timestamp=DDateTime.create(2021, 1, 4),
        open=100.0,
        high=1000.0,
        low=1.0,
        close=110.0,
        volume=10000,
    )
    trader.execute_auto_trades(symbol, wide_candle, False)
    print("Take profit for previous position should not close this new position")
    print("Position:")
    print(trader.position(symbol))
    print("Trades:")
    print(trader.trades(symbol))
    print("")
