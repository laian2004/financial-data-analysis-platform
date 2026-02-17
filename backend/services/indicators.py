"""技术指标计算服务"""

import numpy as np
import pandas as pd


def moving_averages(df: pd.DataFrame, periods: list[int] = None) -> pd.DataFrame:
    """计算简单移动平均线和指数移动平均线"""
    if periods is None:
        periods = [5, 10, 20, 50, 200]
    df = df.copy()
    for p in periods:
        df[f"MA_{p}"] = df["Close"].rolling(window=p).mean()
        df[f"EMA_{p}"] = df["Close"].ewm(span=p, adjust=False).mean()
    return df


def rsi(df: pd.DataFrame, period: int = 14) -> pd.DataFrame:
    """RSI 相对强弱指标"""
    df = df.copy()
    delta = df["Close"].diff()
    gain = delta.where(delta > 0, 0.0).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0.0)).rolling(window=period).mean()
    rs = gain / loss
    df[f"RSI_{period}"] = 100 - (100 / (1 + rs))
    return df


def macd(df: pd.DataFrame, fast: int = 12, slow: int = 26, signal: int = 9) -> pd.DataFrame:
    """MACD 指标"""
    df = df.copy()
    ema_fast = df["Close"].ewm(span=fast, adjust=False).mean()
    ema_slow = df["Close"].ewm(span=slow, adjust=False).mean()
    df["MACD"] = ema_fast - ema_slow
    df["MACD_Signal"] = df["MACD"].ewm(span=signal, adjust=False).mean()
    df["MACD_Hist"] = df["MACD"] - df["MACD_Signal"]
    return df


def bollinger_bands(df: pd.DataFrame, period: int = 20, std_dev: float = 2.0) -> pd.DataFrame:
    """布林带"""
    df = df.copy()
    ma = df["Close"].rolling(window=period).mean()
    std = df["Close"].rolling(window=period).std()
    df["BB_Upper"] = ma + std_dev * std
    df["BB_Middle"] = ma
    df["BB_Lower"] = ma - std_dev * std
    df["BB_Width"] = (df["BB_Upper"] - df["BB_Lower"]) / ma
    return df


def kdj(df: pd.DataFrame, period: int = 9) -> pd.DataFrame:
    """KDJ 随机指标"""
    df = df.copy()
    low_min = df["Low"].rolling(window=period).min()
    high_max = df["High"].rolling(window=period).max()
    rsv = (df["Close"] - low_min) / (high_max - low_min) * 100

    df["K"] = rsv.ewm(com=2, adjust=False).mean()
    df["D"] = df["K"].ewm(com=2, adjust=False).mean()
    df["J"] = 3 * df["K"] - 2 * df["D"]
    return df


def volatility(df: pd.DataFrame, period: int = 20) -> pd.DataFrame:
    """历史波动率"""
    df = df.copy()
    returns = df["Close"].pct_change()
    df[f"Volatility_{period}"] = returns.rolling(window=period).std() * np.sqrt(252)
    return df


def compute_all_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """一次性计算所有技术指标"""
    df = moving_averages(df)
    df = rsi(df)
    df = macd(df)
    df = bollinger_bands(df)
    df = kdj(df)
    df = volatility(df)
    return df


def get_indicator_summary(df: pd.DataFrame) -> dict:
    """获取最新一行的指标摘要"""
    latest = df.dropna().iloc[-1]
    summary = {}
    indicator_cols = [c for c in df.columns if c not in ["Open", "High", "Low", "Close", "Volume"]]
    for col in indicator_cols:
        if col in latest.index:
            summary[col] = round(float(latest[col]), 4)
    return summary