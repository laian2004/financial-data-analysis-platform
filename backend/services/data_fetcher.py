"""数据获取服务：从 yfinance 获取股票数据，带缓存机制"""

from typing import Optional, Dict, List, Tuple
import os
import hashlib
import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta

CACHE_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")


def _cache_key(ticker: str, start: str, end: str, interval: str) -> str:
    raw = f"{ticker}_{start}_{end}_{interval}"
    return hashlib.md5(raw.encode()).hexdigest()


def fetch_stock(
    ticker: str,
    start: str = "2020-01-01",
    end: Optional[str] = None,
    interval: str = "1d",
    use_cache: bool = True,
) -> pd.DataFrame:
    """获取单只股票历史数据，支持本地缓存"""
    if end is None:
        end = datetime.today().strftime("%Y-%m-%d")

    os.makedirs(CACHE_DIR, exist_ok=True)
    cache_file = os.path.join(CACHE_DIR, f"{_cache_key(ticker, start, end, interval)}.csv")

    # 检查缓存（24小时内有效）
    if use_cache and os.path.exists(cache_file):
        mtime = datetime.fromtimestamp(os.path.getmtime(cache_file))
        if datetime.now() - mtime < timedelta(hours=24):
            return pd.read_csv(cache_file, index_col="Date", parse_dates=True)

    stock = yf.Ticker(ticker)
    df = stock.history(start=start, end=end, interval=interval)

    if df.empty:
        raise ValueError(f"无法获取 {ticker} 的数据")

    df.index.name = "Date"
    df = df[["Open", "High", "Low", "Close", "Volume"]]
    df.to_csv(cache_file)
    return df


def fetch_multiple(tickers: List[str], **kwargs) -> Tuple[Dict[str, pd.DataFrame], Dict[str, str]]:
    """批量获取"""
    results = {}
    errors = {}
    for t in tickers:
        try:
            results[t] = fetch_stock(t, **kwargs)
        except Exception as e:
            errors[t] = str(e)
    return results, errors


def search_ticker(query: str) -> List[dict]:
    """搜索股票代码"""
    ticker = yf.Ticker(query)
    try:
        info = ticker.info
        return [{"symbol": query, "name": info.get("longName", query)}]
    except Exception:
        return []
