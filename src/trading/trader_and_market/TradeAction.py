from enum import Enum

from pydantic import Field

from d_util import DBaseModel, DDateTime


class TradeEnum(Enum):
    LONG = 0
    CLOSE_LONG = 1
    SHORT = 2
    CLOSE_SHORT = 3


class BacktestAction(DBaseModel):
    action: TradeEnum = Field(..., description="The type of trade action (for opening or closing a trade)")
    symbol: str
    price: float
    time: DDateTime


class Trade(DBaseModel):
    symbol: str
    action: TradeEnum = Field(..., description="The type of trade action that opened the trade")
    open_price: float
    open_timestamp: DDateTime
    close_price: float
    close_timestamp: DDateTime

    def pnl_pct(self) -> float:
        return (self.close_price - self.open_price) / self.open_price * 100

    def days_hold(self) -> int:
        return (self.close_timestamp - self.open_timestamp).days + 1
