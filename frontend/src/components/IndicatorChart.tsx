import { useState } from "react";
import ReactECharts from "echarts-for-react";
import { fetchIndicators } from "../services/api";
import { Card, Input, Button, Spin, Checkbox, message } from "antd";

export default function IndicatorChart() {
  const [ticker, setTicker] = useState("AAPL");
  const [start, setStart] = useState("2022-01-01");
  const [indicators, setIndicators] = useState(["ma", "rsi", "macd", "bollinger"]);
  const [data, setData] = useState<Record<string, number | string>[]>([]);
  const [loading, setLoading] = useState(false);

  const handleFetch = async () => {
    setLoading(true);
    try {
      const res = await fetchIndicators({ ticker, start, indicators });
      setData(res.data.data);
    } catch {
      message.error("获取指标失败");
    }
    setLoading(false);
  };

  const dates = data.map((d) => d.date);

  const priceOption = {
    title: { text: `${ticker} 价格与技术指标`, left: "center" },
    tooltip: { trigger: "axis" as const },
    legend: { top: 30 },
    xAxis: { type: "category" as const, data: dates },
    yAxis: { type: "value" as const },
    dataZoom: [{ type: "slider" as const, start: 70, end: 100 }],
    series: [
      { name: "Close", type: "line", data: data.map((d) => d.Close), lineStyle: { width: 1.5 } },
      ...(indicators.includes("ma")
        ? [
            { name: "MA_20", type: "line", data: data.map((d) => d.MA_20), lineStyle: { width: 1 } },
            { name: "MA_50", type: "line", data: data.map((d) => d.MA_50), lineStyle: { width: 1 } },
          ]
        : []),
      ...(indicators.includes("bollinger")
        ? [
            { name: "BB_Upper", type: "line", data: data.map((d) => d.BB_Upper), lineStyle: { type: "dashed" as const, width: 1 } },
            { name: "BB_Lower", type: "line", data: data.map((d) => d.BB_Lower), lineStyle: { type: "dashed" as const, width: 1 } },
          ]
        : []),
    ],
  };

  const rsiOption = {
    title: { text: "RSI (14)", left: "center" },
    xAxis: { type: "category" as const, data: dates },
    yAxis: { type: "value" as const, min: 0, max: 100 },
    dataZoom: [{ type: "slider" as const, start: 70, end: 100 }],
    series: [
      { type: "line", data: data.map((d) => d.RSI_14), lineStyle: { width: 1.5 } },
    ],
    visualMap: {
      show: false, pieces: [
        { gt: 70, color: "#e74c3c" },
        { gte: 30, lte: 70, color: "#3498db" },
        { lt: 30, color: "#2ecc71" },
      ],
    },
  };

  const macdOption = {
    title: { text: "MACD", left: "center" },
    xAxis: { type: "category" as const, data: dates },
    yAxis: { type: "value" as const },
    dataZoom: [{ type: "slider" as const, start: 70, end: 100 }],
    series: [
      { name: "MACD", type: "line", data: data.map((d) => d.MACD) },
      { name: "Signal", type: "line", data: data.map((d) => d.MACD_Signal) },
      { name: "Hist", type: "bar", data: data.map((d) => d.MACD_Hist) },
    ],
  };

  const options = [
    { label: "移动平均线", value: "ma" },
    { label: "RSI", value: "rsi" },
    { label: "MACD", value: "macd" },
    { label: "布林带", value: "bollinger" },
    { label: "KDJ", value: "kdj" },
    { label: "波动率", value: "volatility" },
  ];

  return (
    <Card title="技术指标分析" className="panel-card">
      <div className="panel-controls">
        <Input placeholder="股票代码" value={ticker} onChange={(e) => setTicker(e.target.value.toUpperCase())} style={{ width: 120 }} />
        <Input type="date" value={start} onChange={(e) => setStart(e.target.value)} style={{ width: 160 }} />
        <Checkbox.Group options={options} value={indicators} onChange={(v) => setIndicators(v as string[])} />
        <Button type="primary" onClick={handleFetch} loading={loading}>计算</Button>
      </div>
      <Spin spinning={loading}>
        {data.length > 0 ? (
          <>
            <ReactECharts option={priceOption} style={{ height: 350 }} />
            {indicators.includes("rsi") && <ReactECharts option={rsiOption} style={{ height: 200 }} />}
            {indicators.includes("macd") && <ReactECharts option={macdOption} style={{ height: 200 }} />}
          </>
        ) : (
          <div className="panel-empty">选择指标后点击计算</div>
        )}
      </Spin>
    </Card>
  );
}
