from d_util import DDateTime


# Market for the backtest trader
class BacktestMarket:
    def __init__(self) -> None:
        self.__current_time = DDateTime.default_early_datetime()
        self.__current_price = 0.0

    def update(self, current_time: DDateTime, current_price: float) -> None:
        self.__current_time = current_time
        self.__current_price = current_price

    def current_time(self, symbol: str) -> DDateTime:
        return self.__current_time

    def current_price(self, symbol: str) -> float:
        return self.__current_price
