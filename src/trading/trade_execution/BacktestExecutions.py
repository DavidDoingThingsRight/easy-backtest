from pydantic import BaseModel

from d_util import DDate, logger
from src.trading.trade_entities.HistoricalData import HistoricalCandles
from src.trading.trade_signals.BaseTradeSignal import SignalActivation
from src.trading.trade_strategies.BaseTradeStrategy import BaseTradeStrategy
from src.trading.trader_and_market.Market import BacktestMarket
from src.trading.trader_and_market.TradeAction import Trade
from src.trading.trader_and_market.Trader import BacktestTrader


class BacktestExecution:

    def __init__(self, strategy_cls: type[BaseTradeStrategy], params: BaseModel | None = None) -> None:
        self.__strategy_cls = strategy_cls
        self.__params = params

    def run(self, symbols: list[str], start_date: DDate | None, end_date: DDate | None) -> list[Trade]:
        trades = []

        # we will execute stock-by-stock because it's easier to do so
        # for live trading it will be grouped by day
        for symbol in symbols:
            trades.extend(self.run_one_symbol(symbol, start_date, end_date))

        return trades

    def run_one_symbol(self, symbol: str, start_date: DDate | None, end_date: DDate | None) -> list[Trade]:
        try:
            # print(f"Start backtesting symbol {symbol}")
            market = BacktestMarket()
            trader = BacktestTrader(market)
            historical_data = HistoricalCandles(symbol, auto_load=True)
            daily_candles = self.__data_source.get_daily_candles(symbol, start_date=start_date, end_date=end_date)
            historical_data.add_daily_candles(daily_candles)
            if self.__params is None:
                strategy = self.__strategy_cls(symbol, historical_data, trader)
            else:
                strategy = self.__strategy_cls(symbol, historical_data, trader, self.__params)
            for candle in daily_candles:
                historical_data.set_date_limit(candle.start_timestamp.date)

                # on day start
                market.update(candle.start_timestamp, candle.open)
                trader.execute_auto_trades(symbol, candle, True)
                activation = strategy.get_activation(candle.start_timestamp, candle.open)
                if activation == SignalActivation.DAY:
                    strategy.on_day_start(candle)

                # on day end
                market.update(candle.end_timestamp, candle.close)
                trader.execute_auto_trades(symbol, candle, False)
                if activation == SignalActivation.DAY:
                    strategy.on_day_end(candle)

            # close all positions at the end period
            if trader.position(symbol).is_long():
                strategy.close_long()

            new_trades = trader.trades(symbol)
            # print(f"Finish backtesting symbol {symbol}. Executed {len(new_trades)} trades")
            return new_trades
        except Exception as e:
            print(f"Error backtesting symbol {symbol}: {e}", logger.MessageType.ERROR, e)
            return []

