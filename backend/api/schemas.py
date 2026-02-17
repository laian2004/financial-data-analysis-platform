"""API 请求/响应模型"""

from typing import Optional, List
from pydantic import BaseModel, Field


class StockRequest(BaseModel):
    ticker: str = Field(..., description="股票代码", examples=["AAPL"])
    start: str = Field(default="2020-01-01", description="开始日期")
    end: Optional[str] = Field(default=None, description="结束日期")
    interval: str = Field(default="1d", description="数据频率")


class MultiStockRequest(BaseModel):
    tickers: List[str] = Field(..., description="股票代码列表", examples=[["AAPL", "GOOGL"]])
    start: str = Field(default="2020-01-01")
    end: Optional[str] = None


class IndicatorRequest(BaseModel):
    ticker: str
    start: str = "2020-01-01"
    end: Optional[str] = None
    indicators: List[str] = Field(
        default=["ma", "rsi", "macd", "bollinger", "kdj"],
        description="要计算的指标列表",
    )


class CorrelationRequest(BaseModel):
    tickers: List[str]
    start: str = "2020-01-01"
    end: Optional[str] = None
    method: str = Field(default="pearson", description="pearson 或 spearman")


class PCARequest(BaseModel):
    tickers: List[str]
    start: str = "2020-01-01"
    end: Optional[str] = None
    n_components: int = Field(default=3, ge=1, le=10)
