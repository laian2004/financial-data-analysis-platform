"""API 请求/响应模型"""

from pydantic import BaseModel, Field


class StockRequest(BaseModel):
    ticker: str = Field(..., description="股票代码", examples=["AAPL"])
    start: str = Field(default="2020-01-01", description="开始日期")
    end: str | None = Field(default=None, description="结束日期")
    interval: str = Field(default="1d", description="数据频率")


class MultiStockRequest(BaseModel):
    tickers: list[str] = Field(..., description="股票代码列表", examples=[["AAPL", "GOOGL"]])
    start: str = Field(default="2020-01-01")
    end: str | None = None


class IndicatorRequest(BaseModel):
    ticker: str
    start: str = "2020-01-01"
    end: str | None = None
    indicators: list[str] = Field(
        default=["ma", "rsi", "macd", "bollinger", "kdj"],
        description="要计算的指标列表",
    )


class CorrelationRequest(BaseModel):
    tickers: list[str]
    start: str = "2020-01-01"
    end: str | None = None
    method: str = Field(default="pearson", description="pearson 或 spearman")


class PCARequest(BaseModel):
    tickers: list[str]
    start: str = "2020-01-01"
    end: str | None = None
    n_components: int = Field(default=3, ge=1, le=10)
