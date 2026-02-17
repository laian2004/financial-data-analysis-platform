# 金融数据分析平台

基于 Python + React 的全栈金融数据分析平台，支持股票数据获取、技术指标计算、相关性分析和因子分析。

## 功能特性

- 股票历史数据获取与缓存（基于 yfinance）
- 数据清洗与预处理
- 技术指标计算（MA/EMA/RSI/MACD/布林带/KDJ/波动率）
- 相关性分析（Pearson/Spearman）与热力图可视化
- PCA 因子分析
- 风险指标（夏普比率、VaR、CVaR、最大回撤）
- K线图、指标叠加图表展示

## 项目结构

```
├── backend/
│   ├── main.py              # FastAPI 入口
│   ├── api/
│   │   ├── routes.py        # API 路由
│   │   └── schemas.py       # 请求模型
│   ├── services/
│   │   ├── data_fetcher.py  # 数据获取
│   │   ├── data_cleaner.py  # 数据清洗
│   │   ├── indicators.py    # 技术指标
│   │   └── analytics.py     # 统计分析
│   └── requirements.txt
├── frontend/
│   └── src/
│       ├── App.tsx
│       ├── services/api.ts
│       └── components/
│           ├── StockChart.tsx
│           ├── IndicatorChart.tsx
│           └── CorrelationPanel.tsx
└── tests/
    └── test_services.py
```

## 快速开始

### 后端

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn backend.main:app --reload --port 8000
```

API 文档：http://localhost:8000/docs

### 前端

```bash
cd frontend
npm install
npm run dev
```

访问：http://localhost:5173

## API 端点

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/search?q= | 搜索股票代码 |
| POST | /api/stock | 获取股票数据 |
| POST | /api/indicators | 计算技术指标 |
| POST | /api/correlation | 相关性分析 |
| POST | /api/pca | PCA 因子分析 |
| POST | /api/risk | 风险指标计算 |

## 技术栈

- 后端：FastAPI, pandas, numpy, yfinance, scikit-learn, scipy
- 前端：React, TypeScript, Ant Design, ECharts
- 构建：Vite

## License

MIT