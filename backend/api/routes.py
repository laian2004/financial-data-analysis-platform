"""API 路由定义"""

from fastapi import APIRouter, HTTPException
from backend.api.schemas import (
    StockRequest, MultiStockRequest, IndicatorRequest,
    CorrelationRequest, PCARequest,
)
from backend.services.data_fetcher import fetch_stock, search_ticker
from backend.services.data_cleaner import clean_stock_data, compute_returns, get_descriptive_stats
from backend.services.indicators import get_indicator_summary
from backend.services import indicators as ind
from backend.services.analytics import (
    correlation_matrix, covariance_matrix, pca_analysis, risk_metrics, normality_test,
)

router = APIRouter()


@router.get("/search")
def api_search(q: str):
    """搜索股票代码"""
    results = search_ticker(q)
    return {"results": results}


@router.post("/stock")
def api_get_stock(req: StockRequest):
    """获取单只股票数据"""
    try:
        df = fetch_stock(req.ticker, start=req.start, end=req.end, interval=req.interval)
        df = clean_stock_data(df)
        df = compute_returns(df)
        stats = get_descriptive_stats(df)

        records = []
        for date, row in df.iterrows():
            records.append({
                "date": date.strftime("%Y-%m-%d"),
                **{k: round(float(v), 4) if isinstance(v, (float, int)) else v for k, v in row.items()},
            })
        return {"ticker": req.ticker, "data": records, "stats": stats}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/indicators")
def api_indicators(req: IndicatorRequest):
    """计算技术指标"""
    try:
        df = fetch_stock(req.ticker, start=req.start, end=req.end)
        df = clean_stock_data(df)

        if "ma" in req.indicators:
            df = ind.moving_averages(df)
        if "rsi" in req.indicators:
            df = ind.rsi(df)
        if "macd" in req.indicators:
            df = ind.macd(df)
        if "bollinger" in req.indicators:
            df = ind.bollinger_bands(df)
        if "kdj" in req.indicators:
            df = ind.kdj(df)
        if "volatility" in req.indicators:
            df = ind.volatility(df)

        summary = get_indicator_summary(df)
        records = []
        for date, row in df.dropna().iterrows():
            records.append({
                "date": date.strftime("%Y-%m-%d"),
                **{k: round(float(v), 4) for k, v in row.items()},
            })
        return {"ticker": req.ticker, "summary": summary, "data": records}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/correlation")
def api_correlation(req: CorrelationRequest):
    """计算多只股票的相关性矩阵"""
    try:
        returns_dict = {}
        for t in req.tickers:
            df = fetch_stock(t, start=req.start, end=req.end)
            df = clean_stock_data(df)
            returns_dict[t] = df["Close"].pct_change().dropna()

        corr = correlation_matrix(returns_dict, method=req.method)
        cov = covariance_matrix(returns_dict)

        risk = {}
        for t, ret in returns_dict.items():
            risk[t] = risk_metrics(ret)

        return {
            "correlation": {k: {k2: round(v2, 4) for k2, v2 in v.items()} for k, v in corr.to_dict().items()},
            "covariance": {k: {k2: round(v2, 6) for k2, v2 in v.items()} for k, v in cov.to_dict().items()},
            "risk_metrics": risk,
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/pca")
def api_pca(req: PCARequest):
    """PCA 因子分析"""
    try:
        returns_dict = {}
        for t in req.tickers:
            df = fetch_stock(t, start=req.start, end=req.end)
            df = clean_stock_data(df)
            returns_dict[t] = df["Close"].pct_change().dropna()

        result = pca_analysis(returns_dict, n_components=req.n_components)
        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/risk")
def api_risk(req: StockRequest):
    """单只股票风险指标"""
    try:
        df = fetch_stock(req.ticker, start=req.start, end=req.end)
        df = clean_stock_data(df)
        returns = df["Close"].pct_change().dropna()
        metrics = risk_metrics(returns)
        norm_test = normality_test(returns)
        return {"ticker": req.ticker, "risk": metrics, "normality_test": norm_test}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))