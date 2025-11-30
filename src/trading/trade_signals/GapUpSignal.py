from d_util import DDateTime, MarketCalendar, Candle
from src.trading.trade_entities.HistoricalData import HistoricalCandles
from src.trading.trade_signals.BaseTradeSignal import BaseTradeSignal, SignalActivation, SignalValue


class GapUpSignal(BaseTradeSignal):

    def __init__(self, symbol: str, historical_candles: HistoricalCandles, gap_up: float) -> None:
        self.__symbol = symbol
        self.__historical_candles = historical_candles
        self.__gap_up = gap_up

    def get_activation(self, timestamp: DDateTime, price: float) -> SignalActivation:
        previous_market_date = MarketCalendar.previous_market_day(timestamp.date)

        if not self.__historical_candles.has_candle(previous_market_date):
            return SignalActivation.NONE

        previous_close = self.__historical_candles.get_candle(previous_market_date).close
        if price > previous_close * (1 + self.__gap_up):
            return SignalActivation.DAY

        return SignalActivation.NONE

    def on_day_start(self, candle: Candle) -> SignalValue:
        previous_market_date = MarketCalendar.previous_market_day(candle.start_timestamp.date)

        if not self.__historical_candles.has_candle(previous_market_date):
            return SignalValue.NEUTRAL

        previous_close = self.__historical_candles.get_candle(previous_market_date).close
        if candle.open > previous_close * (1 + self.__gap_up):
            return SignalValue.POSITIVE

        return SignalValue.NEUTRAL
