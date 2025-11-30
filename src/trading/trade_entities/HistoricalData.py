import bisect

from d_util import DDate, Candle


# readonly historical data
class HistoricalCandles:
    # if auto_load is true, automatically load any missing data
    def __init__(self, symbol: str, auto_load: bool) -> None:
        # TODO: use backtest candle when we do backtests
        self.__symbol = symbol
        self.__daily_candles: list[Candle] = []
        self.__day_to_candle: dict[DDate, Candle] = {}
        self.__date_limit: DDate | None = None
        self.__auto_load = auto_load

    # manually daily add candles. This can be useful when we don't auto-load
    def add_daily_candles(self, candles: list[Candle]) -> None:
        self.__daily_candles.extend(candles)
        self.__daily_candles = sorted(self.__daily_candles, key=lambda x: x.timestamp)
        for candle in candles:
            self.__day_to_candle[candle.start_timestamp.date] = candle

    # TODO: unify API for get_candle and get_k_candles
    def has_candle(self, date: DDate) -> bool:
        return date in self.__day_to_candle

    def get_candle(self, date: DDate) -> Candle:
        if date not in self.__day_to_candle:
            raise ValueError(f"No candle for {date}")
        if self.__date_limit is not None and date >= self.__date_limit:
            raise ValueError(f"Incorrectly accessing future date {date}. Current date limit is {self.__date_limit}")
        return self.__day_to_candle[date]

    def get_k_candles(self, date: DDate, k: int) -> list[Candle] | None:
        if self.__date_limit is not None and date >= self.__date_limit:
            raise ValueError(f"Incorrectly accessing future date {date}. Current date limit is {self.__date_limit}")
        # starting from date and going back to the past, get k candles
        date_index = bisect.bisect_right(self.__daily_candles, date, key=lambda x: x.timestamp.date)
        start_index = date_index - k
        if start_index < 0:
            return None
        return self.__daily_candles[start_index:date_index]

    # set a limit for backtesting. We cannot access any date >= this date
    def set_date_limit(self, date_limit: DDate) -> None:
        self.__date_limit = date_limit
