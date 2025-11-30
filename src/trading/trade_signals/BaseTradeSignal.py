from abc import abstractmethod
from enum import Enum

from d_util import DDateTime, Candle


class SignalValue(Enum):
    POSITIVE = 0
    NEUTRAL = 1
    NEGATIVE = 2


class SignalActivation(Enum):
    NONE = 0
    DAY = 1


class BaseTradeSignal:

    @abstractmethod
    def get_activation(self, timestamp: DDateTime, price: float) -> SignalActivation:
        raise NotImplementedError

    def on_day_start(self, candle: Candle) -> SignalValue:
        return SignalValue.NEUTRAL

    def on_day_end(self, candle: Candle) -> SignalValue:
        return SignalValue.NEUTRAL
