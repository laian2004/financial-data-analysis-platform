"""数据清洗与预处理服务"""

import numpy as np
import pandas as pd


def clean_stock_data(df: pd.DataFrame) -> pd.DataFrame:
    """清洗股票数据"""
    df = df.copy()
    df = df.ffill().bfill()
    if "Volume" in df.columns:
        df = df[df["Volume"] > 0]
    # 异常值检测：移除日收益率超过 50% 的记录
    returns = df["Close"].pct_change()
    df = df[returns.abs() < 0.5]
    return df


def compute_returns(df: pd.DataFrame) -> pd.DataFrame:
    """计算收益率"""
    df = df.copy()
    df["Return"] = df["Close"].pct_change()
    df["Log_Return"] = np.log(df["Close"] / df["Close"].shift(1))
    df["Cumulative_Return"] = (1 + df["Return"]).cumprod() - 1
    return df


def normalize(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """Min-Max 标准化"""
    df = df.copy()
    for col in columns:
        min_val = df[col].min()
        max_val = df[col].max()
        if max_val > min_val:
            df[f"{col}_norm"] = (df[col] - min_val) / (max_val - min_val)
    return df


def get_descriptive_stats(df: pd.DataFrame) -> dict:
    """描述性统计"""
    close = df["Close"]
    returns = df["Close"].pct_change().dropna()
    return {
        "current_price": round(float(close.iloc[-1]), 2),
        "high_52w": round(float(close.tail(252).max()), 2),
        "low_52w": round(float(close.tail(252).min()), 2),
        "mean_return": round(float(returns.mean()), 6),
        "std_return": round(float(returns.std()), 6),
        "skewness": round(float(returns.skew()), 4),
        "kurtosis": round(float(returns.kurtosis()), 4),
        "total_return": round(float((close.iloc[-1] / close.iloc[0]) - 1), 4),
    }
