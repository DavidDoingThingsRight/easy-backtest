from abc import abstractmethod

from pydantic import BaseModel

from d_util import DDateTime, Candle
from src.trading.trade_entities.HistoricalData import HistoricalCandles
from src.trading.trade_signals.BaseTradeSignal import SignalActivation
from src.trading.trader_and_market.Trader import BaseTrader


class BaseTradeStrategy:

    def __init__(self, symbol: str, historical_data: HistoricalCandles, trader: BaseTrader, params: BaseModel | None = None) -> None:
        self._symbol = symbol
        self._historical_data = historical_data
        self._trader = trader

    def long(self, stop_loss: float | None = None) -> None:
        self._trader.long(self._symbol, stop_loss)

    def close_long(self) -> None:
        self._trader.close_long(self._symbol)

    @abstractmethod
    def get_activation(self, timestamp: DDateTime, price: float) -> SignalActivation:
        raise NotImplementedError

    def on_day_start(self, candle: Candle) -> None:
        pass

    def on_day_end(self, candle: Candle) -> None:
        pass
