import empyrical
import pandas as pd

from d_util import Candle
from src.trading.trader_and_market.TradeAction import Trade


def compute_daily_portfolio(candles: list[Candle], trades: list[Trade]) -> pd.DataFrame:
    assert len(candles) > 0

    cash = 1.0  # Initial cash
    current_position = 0.0

    timestamps = []
    daily_portfolio_values = []

    current_trade_id = 0
    current_date = None
    # iterate through all the existing trading days
    for candle in candles:
        # we assume the input provides daily candles
        # no two candles should have the same date
        assert candle.timestamp.date != current_date
        current_date = candle.timestamp.date

        # if we any remaining trades today, process them
        # this is almost an endless loop, so it depends on internal conditions from breaking it
        while current_trade_id < len(trades):
            trade = trades[current_trade_id]
            # break if there's no trades today
            if trade.open_timestamp.date != current_date and trade.close_timestamp.date != current_date:
                break
            if trade.open_timestamp.date == current_date:
                assert current_position == 0.0
                current_position = cash / trade.open_price
                cash = 0.0
                # break if there's no more trades so we don't loop endlessly
                if trade.close_timestamp.date != current_date:
                    break
            if trade.close_timestamp.date == current_date:
                assert cash == 0.0
                cash += current_position * trade.close_price
                current_position = 0.0
                # increment trade id after all of the trade (open and close) is processed
                # not an endless loop since current_trade_id incremented
                current_trade_id += 1

        # value at end of day, after all actions are performed
        portfolio_value = cash + current_position * candle.close

        daily_portfolio_values.append(portfolio_value)
        timestamps.append(candle.timestamp)

    df = pd.DataFrame({"timestamp": timestamps, "portfolio_value": daily_portfolio_values})
    df.set_index("timestamp", inplace=True)

    return df


def compute_daily_buy_and_hold(candles: list[Candle]) -> pd.DataFrame:
    buy_and_hold_position = 1 / candles[0].open

    timestamps = []
    buy_and_hold_values = []

    for candle in candles:
        # value at end of day
        buy_and_hold_value = buy_and_hold_position * candle.close
        buy_and_hold_values.append(buy_and_hold_value)
        timestamps.append(candle.timestamp)

    df = pd.DataFrame({"timestamp": timestamps, "portfolio_value": buy_and_hold_values})
    df.set_index("timestamp", inplace=True)

    return df


# compute and compare the portfolio stats for my strategy vs buy & hold
def compute_portfolio_stats(candles: list[Candle], trades: list[Trade], offset: int = 0) -> pd.DataFrame:
    buy_and_hold_df = compute_daily_buy_and_hold(candles[offset:])
    buy_and_hold_daily_return = buy_and_hold_df["portfolio_value"].pct_change().to_numpy()

    strat_df = compute_daily_portfolio(candles[offset:], trades)
    strat_daily_return = strat_df["portfolio_value"].pct_change().to_numpy()

    data = {
        "Annual Return": [empyrical.annual_return(buy_and_hold_daily_return), empyrical.annual_return(strat_daily_return)],
        "Sortino Ratio": [empyrical.sortino_ratio(buy_and_hold_daily_return), empyrical.sortino_ratio(strat_daily_return)],
        "Sharpe Ratio": [empyrical.sharpe_ratio(buy_and_hold_daily_return), empyrical.sharpe_ratio(strat_daily_return)],
        "Downside Risk": [empyrical.downside_risk(buy_and_hold_daily_return), empyrical.downside_risk(strat_daily_return)],
        "Annual Volitility": [empyrical.annual_volatility(buy_and_hold_daily_return), empyrical.annual_volatility(strat_daily_return)],
        "Max Drawdown": [empyrical.max_drawdown(buy_and_hold_daily_return), empyrical.max_drawdown(strat_daily_return)],
    }

    strategies = ["Buy And Hold", "My Strategy"]

    return pd.DataFrame(data, index=strategies)
