"""后端服务单元测试"""

import numpy as np
import pandas as pd
import pytest
from backend.services.data_cleaner import clean_stock_data, compute_returns, get_descriptive_stats
from backend.services.indicators import (
    moving_averages, rsi, macd, bollinger_bands, kdj, volatility, compute_all_indicators,
)
from backend.services.analytics import (
    correlation_matrix, risk_metrics, normality_test,
)


@pytest.fixture
def sample_df():
    """生成模拟股票数据"""
    np.random.seed(42)
    dates = pd.date_range("2023-01-01", periods=200, freq="B")
    close = 100 + np.cumsum(np.random.randn(200) * 0.5)
    return pd.DataFrame({
        "Open": close + np.random.randn(200) * 0.2,
        "High": close + abs(np.random.randn(200) * 0.5),
        "Low": close - abs(np.random.randn(200) * 0.5),
        "Close": close,
        "Volume": np.random.randint(1000000, 5000000, 200),
    }, index=dates)


class TestDataCleaner:
    def test_clean_removes_zero_volume(self, sample_df):
        df = sample_df.copy()
        df.iloc[5, df.columns.get_loc("Volume")] = 0
        cleaned = clean_stock_data(df)
        assert (cleaned["Volume"] > 0).all()

    def test_compute_returns(self, sample_df):
        df = compute_returns(sample_df)
        assert "Return" in df.columns
        assert "Log_Return" in df.columns
        assert "Cumulative_Return" in df.columns

    def test_descriptive_stats(self, sample_df):
        df = compute_returns(sample_df)
        stats = get_descriptive_stats(df)
        assert "current_price" in stats
        assert "sharpe_ratio" not in stats  # 这是 analytics 的功能


class TestIndicators:
    def test_moving_averages(self, sample_df):
        df = moving_averages(sample_df, periods=[5, 20])
        assert "MA_5" in df.columns
        assert "EMA_20" in df.columns

    def test_rsi(self, sample_df):
        df = rsi(sample_df)
        vals = df["RSI_14"].dropna()
        assert vals.min() >= 0
        assert vals.max() <= 100

    def test_macd(self, sample_df):
        df = macd(sample_df)
        assert "MACD" in df.columns
        assert "MACD_Signal" in df.columns
        assert "MACD_Hist" in df.columns

    def test_bollinger_bands(self, sample_df):
        df = bollinger_bands(sample_df)
        valid = df.dropna()
        assert (valid["BB_Upper"] >= valid["BB_Lower"]).all()

    def test_kdj(self, sample_df):
        df = kdj(sample_df)
        assert "K" in df.columns
        assert "D" in df.columns
        assert "J" in df.columns

    def test_compute_all(self, sample_df):
        df = compute_all_indicators(sample_df)
        assert len(df.columns) > 10


class TestAnalytics:
    def test_correlation_matrix(self, sample_df):
        returns = {
            "A": sample_df["Close"].pct_change().dropna(),
            "B": (sample_df["Close"] * 1.1).pct_change().dropna(),
        }
        corr = correlation_matrix(returns)
        assert corr.shape == (2, 2)
        assert abs(corr.loc["A", "A"] - 1.0) < 1e-6

    def test_risk_metrics(self, sample_df):
        returns = sample_df["Close"].pct_change().dropna()
        metrics = risk_metrics(returns)
        assert "sharpe_ratio" in metrics
        assert "max_drawdown" in metrics
        assert metrics["max_drawdown"] <= 0

    def test_normality_test(self, sample_df):
        returns = sample_df["Close"].pct_change().dropna()
        result = normality_test(returns)
        assert "jarque_bera" in result
        assert "shapiro_wilk" in result
