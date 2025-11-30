# import datetime
#
# import pandas as pd
# import pytest
#
# from data_and_database.src.common.database_objects import Dividend, StockSplit
# from data_and_database.src.util import data_transformation
# from d_util import DDate, DDateTime
# from tests.utils.file_cmp_test_framework import output_test
#
#
# @pytest.mark.usefixtures("output_test")
# def test_adjust_daily_candles_split():
#     candle_df = pd.DataFrame(
#         [
#             {"date": datetime.date(2025, 2, 11), "open": 100.0, "high": 110.0, "low": 90.0, "close": 107.0, "volume": 1000000},
#             {"date": datetime.date(2025, 2, 12), "open": 110.0, "high": 115.0, "low": 95.0, "close": 108.0, "volume": 1000000},
#             {"date": datetime.date(2025, 2, 13), "open": 110.0, "high": 115.0, "low": 95.0, "close": 109.0, "volume": 1000000},
#             {"date": datetime.date(2025, 2, 14), "open": 110.0, "high": 115.0, "low": 95.0, "close": 110.0, "volume": 1000000},
#             {"date": datetime.date(2025, 2, 17), "open": 110.0, "high": 115.0, "low": 95.0, "close": 111.0, "volume": 1000000},
#         ]
#     )
#
#     # Split on 2025-02-12 and 2025-02-14
#     splits = [
#         StockSplit(
#             symbol="TEST",
#             effective_date=DDate.create(2025, 2, 12).raw_date,
#             split_factor=2.0,
#         ),
#         StockSplit(
#             symbol="TEST",
#             effective_date=DDate.create(2025, 2, 14).raw_date,
#             split_factor=0.5,
#         ),
#     ]
#
#     adjusted_candles = data_transformation.back_adjust_daily_stock_data(candle_df, [], splits)
#     print("Original Candles:")
#     print(candle_df)
#     print(f"Splits: {splits}")
#     print("Adjusted Candles:")
#     print(adjusted_candles)
#
#
# @pytest.mark.usefixtures("output_test")
# def test_adjust_minute_candles_split():
#     # 3 minute candles per day, 5 days
#     candle_df = pd.DataFrame(
#         [
#             {"timestamp": DDateTime.create(2025, 2, 11, 9, 30).raw_datetime, "open": 100.0, "high": 110.0, "low": 90.0, "close": 107.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 11, 9, 31).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 108.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 11, 9, 32).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 109.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 12, 9, 30).raw_datetime, "open": 100.0, "high": 110.0, "low": 90.0, "close": 107.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 12, 9, 31).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 108.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 12, 9, 32).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 109.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 13, 9, 30).raw_datetime, "open": 100.0, "high": 110.0, "low": 90.0, "close": 107.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 13, 9, 31).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 108.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 13, 9, 32).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 109.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 14, 9, 30).raw_datetime, "open": 100.0, "high": 110.0, "low": 90.0, "close": 107.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 14, 9, 31).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 108.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 14, 9, 32).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 109.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 17, 9, 30).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 110.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 17, 9, 31).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 110.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 17, 9, 32).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 110.0, "volume": 1000000},
#         ]
#     )
#
#     # Split on 2025-02-12 and 2025-02-14
#     splits = [
#         StockSplit(
#             symbol="TEST",
#             effective_date=DDate.create(2025, 2, 12).raw_date,
#             split_factor=2.0,
#         ),
#         StockSplit(
#             symbol="TEST",
#             effective_date=DDate.create(2025, 2, 14).raw_date,
#             split_factor=0.5,
#         ),
#     ]
#
#     adjusted_candles = data_transformation.back_adjust_minute_stock_data(candle_df, [], splits)
#     print("Original Candles:")
#     print(candle_df)
#     print(f"Splits: {splits}")
#     print("Adjusted Candles:")
#     print(adjusted_candles)
#
#
# @pytest.mark.usefixtures("output_test")
# def test_adjust_daily_candles_dividend():
#     candle_df = pd.DataFrame(
#         [
#             {"date": datetime.date(2025, 2, 11), "open": 100.0, "high": 110.0, "low": 90.0, "close": 107.0, "volume": 1000000},
#             {"date": datetime.date(2025, 2, 12), "open": 110.0, "high": 115.0, "low": 95.0, "close": 108.0, "volume": 1000000},
#             {"date": datetime.date(2025, 2, 13), "open": 110.0, "high": 115.0, "low": 95.0, "close": 109.0, "volume": 1000000},
#             {"date": datetime.date(2025, 2, 14), "open": 110.0, "high": 115.0, "low": 95.0, "close": 110.0, "volume": 1000000},
#             {"date": datetime.date(2025, 2, 17), "open": 110.0, "high": 115.0, "low": 95.0, "close": 111.0, "volume": 1000000},
#         ]
#     )
#
#     # Dividend on 2025-02-12 and 2025-02-14
#     dividends = [
#         Dividend(
#             symbol="TEST",
#             ex_dividend_date=DDate.create(2025, 2, 12).raw_date,
#             declaration_date=None,
#             record_date=None,
#             payment_date=None,
#             amount=1.0,
#             close=108.0,
#         ),
#         Dividend(
#             symbol="TEST",
#             ex_dividend_date=DDate.create(2025, 2, 14).raw_date,
#             declaration_date=None,
#             record_date=None,
#             payment_date=None,
#             amount=2.0,
#             close=110.0,
#         ),
#     ]
#
#     adjusted_candles = data_transformation.back_adjust_daily_stock_data(candle_df, dividends, [])
#     print("Original Candles:")
#     print(candle_df)
#     print(f"Dividends: {dividends}")
#     print("Adjusted Candles:")
#     print(adjusted_candles)
#
#
# @pytest.mark.usefixtures("output_test")
# def test_adjust_minute_candles_dividend():
#     # 3 minute candles per day, 5 days
#     candle_df = pd.DataFrame(
#         [
#             {"timestamp": DDateTime.create(2025, 2, 11, 9, 30).raw_datetime, "open": 100.0, "high": 110.0, "low": 90.0, "close": 107.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 11, 9, 31).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 108.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 11, 9, 32).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 109.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 12, 9, 30).raw_datetime, "open": 100.0, "high": 110.0, "low": 90.0, "close": 107.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 12, 9, 31).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 108.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 12, 9, 32).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 109.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 13, 9, 30).raw_datetime, "open": 100.0, "high": 110.0, "low": 90.0, "close": 107.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 13, 9, 31).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 108.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 13, 9, 32).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 109.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 14, 9, 30).raw_datetime, "open": 100.0, "high": 110.0, "low": 90.0, "close": 107.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 14, 9, 31).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 108.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 14, 9, 32).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 109.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 17, 9, 30).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 110.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 17, 9, 31).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 110.0, "volume": 1000000},
#             {"timestamp": DDateTime.create(2025, 2, 17, 9, 32).raw_datetime, "open": 110.0, "high": 115.0, "low": 95.0, "close": 110.0, "volume": 1000000},
#         ]
#     )
#
#     # Dividends on 2025-02-12 and 2025-02-14
#     dividends = [
#         Dividend(
#             symbol="TEST",
#             ex_dividend_date=DDate.create(2025, 2, 12).raw_date,
#             declaration_date=None,
#             record_date=None,
#             payment_date=None,
#             amount=1.0,
#             close=108.0,
#         ),
#         Dividend(
#             symbol="TEST",
#             ex_dividend_date=DDate.create(2025, 2, 14).raw_date,
#             declaration_date=None,
#             record_date=None,
#             payment_date=None,
#             amount=2.0,
#             close=110.0,
#         ),
#     ]
#
#     adjusted_candles = data_transformation.back_adjust_minute_stock_data(candle_df, dividends, [])
#     print("Original Candles:")
#     print(candle_df)
#     print(f"Dividends: {dividends}")
#     print("Adjusted Candles:")
#     print(adjusted_candles)
