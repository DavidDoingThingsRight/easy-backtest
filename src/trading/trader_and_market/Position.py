from enum import Enum

from d_util import DBaseModel, DDateTime


class DPositionType(Enum):
    NONE = 0
    LONG = 1
    SHORT = 2


class DPosition(DBaseModel):
    symbol: str
    position_type: DPositionType
    price: float
    timestamp: DDateTime
    quantity: float

    def is_empty(self) -> bool:
        return self.position_type == DPositionType.NONE

    def is_long(self) -> bool:
        return self.position_type == DPositionType.LONG
