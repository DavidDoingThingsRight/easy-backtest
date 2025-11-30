from d_util import DDateTime, logger, Candle
from src.trading.trader_and_market.Market import BacktestMarket
from src.trading.trader_and_market.Position import DPosition, DPositionType
from src.trading.trader_and_market.TradeAction import BacktestAction, Trade, TradeEnum
from src.trading.trader_and_market.TradeHistory import TradeHistory


class BaseTrader:
    def long(self, symbol: str, stop_loss: float | None = None) -> None:
        raise NotImplementedError

    def close_long(self, symbol: str) -> None:
        raise NotImplementedError

    def position(self, symbol: str) -> DPosition:
        raise NotImplementedError

    def set_stop_loss(self, symbol: str, stop_loss: float) -> None:
        raise NotImplementedError

    def set_take_profit(self, symbol: str, take_profit: float) -> None:
        raise NotImplementedError


class BacktestTrader(BaseTrader):
    def __init__(self, market: BacktestMarket) -> None:
        super().__init__()
        self.__market = market
        self.__trade_history = TradeHistory()
        self.__stop_loss: dict[str, float] = {}
        self.__take_profit: dict[str, float] = {}

    def long(self, symbol: str, stop_loss: float | None = None) -> None:
        new_action = BacktestAction(action=TradeEnum.LONG, symbol=symbol, price=self.__market.current_price(symbol), time=self.__market.current_time(symbol))
        self.__trade_history.run_action(new_action)
        logger.log_info(str(new_action))
        if stop_loss is not None:
            self.set_stop_loss(symbol, stop_loss)

    def close_long(self, symbol: str) -> None:
        self._close_long_at(symbol, self.__market.current_price(symbol), self.__market.current_time(symbol))

    def _close_long_at(self, symbol: str, price: float, time: DDateTime) -> None:
        new_action = BacktestAction(action=TradeEnum.CLOSE_LONG, symbol=symbol, price=price, time=time)
        self.__trade_history.run_action(new_action)
        logger.log_info(str(new_action))
        # since we don't have the stock anymore, we also want to clear stop loss and take profit
        if symbol in self.__stop_loss:
            del self.__stop_loss[symbol]
        if symbol in self.__take_profit:
            del self.__take_profit[symbol]

    def position(self, symbol: str) -> DPosition:
        return self.__trade_history.position(symbol)

    def trades(self, symbol: str) -> list[Trade]:
        return self.__trade_history.trades(symbol)

    def set_stop_loss(self, symbol: str, stop_loss: float) -> None:
        self.__stop_loss[symbol] = stop_loss

    def set_take_profit(self, symbol: str, take_profit: float) -> None:
        self.__take_profit[symbol] = take_profit

    # try out stop_loss and take_profit on the given candle
    def execute_auto_trades(self, symbol: str, candle: Candle, start_of_candle: bool) -> None:
        if self.position(symbol).is_empty():
            return

        assert candle.timestamp >= self.position(symbol).timestamp
        if self.position(symbol).is_long():
            # if we own the stock before the candle starts, we can try to sell it at candle open
            if symbol in self.__stop_loss and self.position(symbol).timestamp < candle.start_timestamp and candle.open <= self.__stop_loss[symbol]:
                self._close_long_at(symbol, candle.open, candle.timestamp)
                return
            if symbol in self.__take_profit and self.position(symbol).timestamp < candle.start_timestamp and candle.open >= self.__take_profit[symbol]:
                self._close_long_at(symbol, candle.open, candle.timestamp)
                return

            # at start of candle, we only have access to Open price
            if start_of_candle:
                return

            # next, can try to see if we will sell the during the candle interval
            if symbol in self.__stop_loss and candle.low <= self.__stop_loss[symbol]:
                self._close_long_at(symbol, self.__stop_loss[symbol], candle.timestamp)
            if symbol in self.__take_profit and candle.high >= self.__take_profit[symbol]:
                self._close_long_at(symbol, self.__take_profit[symbol], candle.timestamp)
