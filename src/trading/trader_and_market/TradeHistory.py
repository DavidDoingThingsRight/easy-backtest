from d_util import DDateTime, logger
from src.trading.trader_and_market.Position import DPosition, DPositionType
from src.trading.trader_and_market.TradeAction import BacktestAction, Trade, TradeEnum


class TradeHistory:
    def __init__(self) -> None:
        self.__position: dict[str, DPosition] = {}
        self.__trades: dict[str, list[Trade]] = {}

    def position(self, symbol: str) -> DPosition:
        if symbol not in self.__position:
            # if symbol is never assigned or accessed:
            # 1. initialize position to none
            # 2. set dummy price & timestamps
            self.__position[symbol] = DPosition(symbol=symbol, position_type=DPositionType.NONE, price=0, timestamp=DDateTime.create(1999, 1, 1), quantity=0)
        return self.__position[symbol]

    def _set_position(self, symbol: str, position: DPosition) -> None:
        self.__position[symbol] = position

    def _add_trade(self, new_trade: Trade) -> None:
        symbol = new_trade.symbol
        if symbol not in self.__trades:
            self.__trades[symbol] = []
        self.__trades[symbol].append(new_trade)

    def trades(self, symbol: str) -> list[Trade]:
        if symbol not in self.__trades:
            self.__trades[symbol] = []
        return self.__trades[symbol]

    def run_action(self, action: BacktestAction) -> None:
        symbol = action.symbol
        match action.action:
            case TradeEnum.LONG:
                assert self.position(symbol).is_empty()
                self._set_position(symbol, DPosition(symbol=symbol, position_type=DPositionType.LONG, price=action.price, timestamp=action.time, quantity=1))
            case TradeEnum.CLOSE_LONG:
                assert self.position(symbol).is_long()
                current_position = self.position(symbol)
                # record the trade
                current_trade = Trade(
                    symbol=symbol,
                    action=TradeEnum.LONG,
                    open_price=current_position.price,
                    open_timestamp=current_position.timestamp,
                    close_price=action.price,
                    close_timestamp=action.time,
                )
                self._add_trade(current_trade)
                logger.log_info(str(current_trade))
                logger.log_info(f"Profit/loss from trade: {current_trade.pnl_pct()}")
                # reset position to none now that trade is closed
                self._set_position(symbol, DPosition(symbol=symbol, position_type=DPositionType.NONE, price=0, timestamp=DDateTime.create(1999, 1, 1), quantity=0))
