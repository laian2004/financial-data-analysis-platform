"""统计分析服务：相关性分析、因子分析"""

from typing import Dict
import numpy as np
import pandas as pd
from scipy import stats


def correlation_matrix(returns_dict: Dict[str, pd.Series], method: str = "pearson") -> pd.DataFrame:
    """计算多只股票收益率的相关性矩阵

    Args:
        returns_dict: {ticker: returns_series}
        method: 'pearson' 或 'spearman'
    """
    df = pd.DataFrame(returns_dict).dropna()
    if method == "spearman":
        return df.corr(method="spearman")
    return df.corr(method="pearson")


def covariance_matrix(returns_dict: Dict[str, pd.Series]) -> pd.DataFrame:
    """协方差矩阵（年化）"""
    df = pd.DataFrame(returns_dict).dropna()
    return df.cov() * 252


def pca_analysis(returns_dict: Dict[str, pd.Series], n_components: int = 3) -> dict:
    """PCA 主成分分析"""
    from sklearn.decomposition import PCA
    from sklearn.preprocessing import StandardScaler

    df = pd.DataFrame(returns_dict).dropna()
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(df)

    pca = PCA(n_components=min(n_components, len(df.columns)))
    components = pca.fit_transform(X_scaled)

    return {
        "explained_variance_ratio": pca.explained_variance_ratio_.tolist(),
        "cumulative_variance": np.cumsum(pca.explained_variance_ratio_).tolist(),
        "loadings": pd.DataFrame(
            pca.components_.T,
            columns=[f"PC{i+1}" for i in range(pca.n_components_)],
            index=df.columns,
        ).round(4).to_dict(orient="index"),
        "components": components.tolist(),
    }


def risk_metrics(returns: pd.Series, risk_free_rate: float = 0.02) -> dict:
    """风险指标计算"""
    annual_return = returns.mean() * 252
    annual_vol = returns.std() * np.sqrt(252)
    sharpe = (annual_return - risk_free_rate) / annual_vol if annual_vol > 0 else 0

    # VaR (95%)
    var_95 = float(np.percentile(returns.dropna(), 5))
    # CVaR
    cvar_95 = float(returns[returns <= var_95].mean()) if len(returns[returns <= var_95]) > 0 else var_95

    # 最大回撤
    cumulative = (1 + returns).cumprod()
    peak = cumulative.cummax()
    drawdown = (cumulative - peak) / peak
    max_drawdown = float(drawdown.min())

    return {
        "annual_return": round(annual_return, 4),
        "annual_volatility": round(annual_vol, 4),
        "sharpe_ratio": round(sharpe, 4),
        "var_95": round(var_95, 6),
        "cvar_95": round(cvar_95, 6),
        "max_drawdown": round(max_drawdown, 4),
    }


def normality_test(returns: pd.Series) -> dict:
    """正态性检验"""
    stat_jb, p_jb = stats.jarque_bera(returns.dropna())
    stat_sw, p_sw = stats.shapiro(returns.dropna()[:5000])
    return {
        "jarque_bera": {"statistic": round(float(stat_jb), 4), "p_value": round(float(p_jb), 6)},
        "shapiro_wilk": {"statistic": round(float(stat_sw), 4), "p_value": round(float(p_sw), 6)},
    }
