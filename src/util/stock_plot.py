import plotly.graph_objects as go
from plotly import subplots

from src.trading import stock_analysis
from d_util import Candle
from src.trading.trader_and_market.TradeAction import Trade

###############################################################
# Section for plotting portfolio comparison and indices
################################################################


def generate_portfolio_comparison_traces(candles: list[Candle], trades: list[Trade], skip_days: int) -> tuple[go.Scatter, go.Scatter]:
    daily_portfolio_df = stock_analysis.compute_daily_portfolio(candles[skip_days:], trades)
    buy_and_hold_df = stock_analysis.compute_daily_buy_and_hold(candles[skip_days:])

    daily_portfolio_trace = go.Scatter(x=daily_portfolio_df.index, y=daily_portfolio_df["portfolio_value"], mode="lines", name="Trading Strategy Portfolio Value", line={"color": "blue"})
    buy_and_hold_trace = go.Scatter(x=buy_and_hold_df.index, y=buy_and_hold_df["portfolio_value"], mode="lines", name="Buy and Hold Portfolio Value", line={"color": "green"})
    return daily_portfolio_trace, buy_and_hold_trace


def generate_candlestick_trace(candles: list[Candle]) -> go.Candlestick:
    return go.Candlestick(
        x=[c.timestamp for c in candles],
        open=[c.open for c in candles],
        high=[c.high for c in candles],
        low=[c.low for c in candles],
        close=[c.close for c in candles],
        increasing_line_color="green",
        decreasing_line_color="red",
        name="Candlestick",
    )


def generate_volume_trace(candles: list[Candle]) -> go.Bar:
    return go.Bar(x=[c.timestamp for c in candles], y=[c.volume for c in candles], marker_color="rgba(0, 123, 255, 0.9)", name="Volume")


def generate_buy_sell_positions(trades: list[Trade]) -> list[go.Scatter]:
    shift_up = 1.1
    traces = []

    for trade in trades:
        # Calculate gain/loss
        gain_loss = trade.pnl_pct()
        color = "red" if gain_loss < 0 else "green"

        # Add a single scatter trace with hover text
        traces.append(
            go.Scatter(
                x=[trade.open_timestamp, trade.close_timestamp],
                y=[trade.open_price * shift_up, trade.close_price * shift_up],
                mode="lines+markers",
                line={"color": color, "width": 2, "dash": "dash"},
                marker={
                    "size": 10,
                    "symbol": ["triangle-up", "triangle-down"],  # Set different symbols
                    "color": [color, color],  # Use the same color for both markers
                },
                hoverinfo="text",
                text=[
                    f"LONG<br>Entry: {trade.open_price:.2f} at {trade.open_timestamp}<br>Exit: {trade.close_price:.2f} at {trade.close_timestamp}<br>Gain/Loss: {gain_loss:.2f}%",
                    f"CLOSE_LONG<br>Entry: {trade.open_price:.2f} at {trade.open_timestamp}<br>Exit: {trade.close_price:.2f} at {trade.close_timestamp}<br>Gain/Loss: {gain_loss:.2f}%",
                ],
                showlegend=False,
            )
        )

    return traces


def generate_portfolio_fig(candles: list[Candle], trades: list[Trade], skip_days: int) -> go.Figure:
    fig = subplots.make_subplots(
        rows=3,
        cols=1,
        shared_xaxes=True,
        vertical_spacing=0.1,
        subplot_titles=["Portfolio Comparison", "Candlestick Chart", "Volume"],
        row_heights=[0.45, 0.45, 0.1],
    )

    # Subplot 1
    # Add portfolio comparison traces
    daily_portfolio_trace, buy_and_hold_trace = generate_portfolio_comparison_traces(candles, trades, skip_days)
    fig.add_trace(daily_portfolio_trace, row=1, col=1)
    fig.add_trace(buy_and_hold_trace, row=1, col=1)
    fig.update_layout(
        xaxis={
            "rangeslider": {"visible": False},
            "fixedrange": False,
            "title": "Date",
        },
        yaxis={"showgrid": True, "fixedrange": False, "title": "Price"},
    )

    # Subplot 2
    # Add candlestick trace
    candlestick_trace = generate_candlestick_trace(candles)
    fig.add_trace(candlestick_trace, row=2, col=1)
    # Add buy/sell traces
    for trace in generate_buy_sell_positions(trades):
        fig.add_trace(trace, row=2, col=1)

    fig.update_layout(
        xaxis2={
            "rangeslider": {"visible": False},
            "fixedrange": False,
            "title": "Date",
        },
        yaxis2={"showgrid": True, "fixedrange": False, "title": "Price"},
    )

    # Subplot 3
    # Add volume trace
    volume_trace = generate_volume_trace(candles)
    fig.add_trace(volume_trace, row=3, col=1)

    fig.update_layout(
        xaxis3={
            "rangeslider": {"visible": True},
            "fixedrange": False,
            "title": "Date",
        },
        yaxis3={"showgrid": False, "fixedrange": True, "title": "Volume"},
    )

    title = "Please use fig.update_layout to update the title. Include statistics and stock symbol."

    # Update layout for titles and axis labels
    fig.update_layout(
        title=title,
        height=1200,
    )

    return fig
