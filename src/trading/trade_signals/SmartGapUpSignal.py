from d_util import DDateTime, MarketCalendar, Candle
from src.trading.trade_entities.HistoricalData import HistoricalCandles
from src.trading.trade_signals.BaseTradeSignal import BaseTradeSignal, SignalActivation, SignalValue


class SmartGapUpSignal(BaseTradeSignal):

    def __init__(self, symbol: str, historical_candles: HistoricalCandles, gap_up_pct: float, atr_multiplier: float) -> None:
        self.__symbol = symbol
        self.__historical_candles = historical_candles
        self.__gap_up_pct = gap_up_pct
        self.__atr_multiplier = atr_multiplier

    def get_activation(self, timestamp: DDateTime, price: float) -> SignalActivation:
        previous_market_date = MarketCalendar.previous_market_day(timestamp.date)

        if not self.__historical_candles.has_candle(previous_market_date):
            return SignalActivation.NONE

        previous_close = self.__historical_candles.get_candle(previous_market_date).close
        previous_atr = self.__historical_candles.get_atr(previous_market_date)
        if previous_atr is None:
            return SignalActivation.NONE

        # only activate if price is above both absolute and relative thresholds
        if price <= previous_close * (1 + self.__gap_up_pct):
            return SignalActivation.NONE
        elif price <= previous_close + self.__atr_multiplier * previous_atr:
            return SignalActivation.NONE
        else:
            return SignalActivation.DAY

    def on_day_start(self, candle: Candle) -> SignalValue:
        previous_market_date = MarketCalendar.previous_market_day(candle.start_timestamp.date)

        if not self.__historical_candles.has_candle(previous_market_date):
            return SignalValue.NEUTRAL

        previous_close = self.__historical_candles.get_candle(previous_market_date).close
        previous_atr = self.__historical_candles.get_atr(previous_market_date)
        assert previous_atr is not None

        if candle.open <= previous_close * (1 + self.__gap_up_pct):
            return SignalValue.NEUTRAL
        elif candle.open <= previous_close + self.__atr_multiplier * previous_atr:
            return SignalValue.NEUTRAL
        else:
            return SignalValue.POSITIVE
