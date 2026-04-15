import { useState } from "react";
import ReactECharts from "echarts-for-react";
import { fetchCorrelation } from "../services/api";
import { Card, Input, Button, Spin, Select, Descriptions, message } from "antd";

export default function CorrelationPanel() {
  const [tickers, setTickers] = useState("AAPL,GOOGL,MSFT,JPM,GS");
  const [start, setStart] = useState("2020-01-01");
  const [method, setMethod] = useState("pearson");
  const [corrData, setCorrData] = useState<Record<string, Record<string, number>> | null>(null);
  const [riskData, setRiskData] = useState<Record<string, Record<string, number>> | null>(null);
  const [loading, setLoading] = useState(false);

  const handleFetch = async () => {
    const tickerList = tickers.split(",").map((t) => t.trim()).filter(Boolean);
    if (tickerList.length < 2) {
      message.warning("请输入至少2只股票");
      return;
    }
    setLoading(true);
    try {
      const res = await fetchCorrelation({ tickers: tickerList, start, method });
      setCorrData(res.data.correlation);
      setRiskData(res.data.risk_metrics);
    } catch {
      message.error("分析失败");
    }
    setLoading(false);
  };

  const heatmapOption = () => {
    if (!corrData) return {};
    const keys = Object.keys(corrData);
    const data: [number, number, number][] = [];
    keys.forEach((k1, i) => {
      keys.forEach((k2, j) => {
        data.push([j, i, corrData[k1][k2]]);
      });
    });
    return {
      title: { text: `${method} 相关性矩阵`, left: "center" },
      tooltip: { formatter: (p: { data: number[] }) => `${keys[p.data[1]]} - ${keys[p.data[0]]}: ${p.data[2].toFixed(4)}` },
      xAxis: { type: "category" as const, data: keys },
      yAxis: { type: "category" as const, data: keys },
      visualMap: { min: -1, max: 1, inRange: { color: ["#2166ac", "#f7f7f7", "#b2182b"] } },
      series: [{ type: "heatmap", data, label: { show: true, formatter: (p: { data: number[] }) => p.data[2].toFixed(2) } }],
    };
  };

  return (
    <Card title="相关性分析" className="panel-card">
      <div className="panel-controls">
        <Input placeholder="股票代码（逗号分隔）" value={tickers} onChange={(e) => setTickers(e.target.value.toUpperCase())} style={{ width: 300 }} />
        <Input type="date" value={start} onChange={(e) => setStart(e.target.value)} style={{ width: 160 }} />
        <Select value={method} onChange={setMethod} style={{ width: 120 }} options={[{ value: "pearson", label: "Pearson" }, { value: "spearman", label: "Spearman" }]} />
        <Button type="primary" onClick={handleFetch} loading={loading}>分析</Button>
      </div>
      <Spin spinning={loading}>
        {corrData ? <ReactECharts option={heatmapOption()} style={{ height: 400 }} /> : <div className="panel-empty">请输入至少两只股票后点击分析</div>}
        {riskData && (
          <Descriptions bordered size="small" column={3} style={{ marginTop: 16 }} title="风险指标">
            {Object.entries(riskData).map(([t, m]) => (
              <Descriptions.Item key={t} label={t}>
                年化收益: {(m.annual_return * 100).toFixed(2)}% | 波动率: {(m.annual_volatility * 100).toFixed(2)}% | Sharpe: {m.sharpe_ratio} | MaxDD: {(m.max_drawdown * 100).toFixed(2)}%
              </Descriptions.Item>
            ))}
          </Descriptions>
        )}
      </Spin>
    </Card>
  );
}
