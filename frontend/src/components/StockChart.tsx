import { useState } from "react";
import ReactECharts from "echarts-for-react";
import { fetchStock } from "../services/api";
import { Card, Input, Button, Spin, Descriptions, message } from "antd";

interface StockRecord {
  date: string;
  Open: number;
  High: number;
  Low: number;
  Close: number;
  Volume: number;
}

export default function StockChart() {
  const [ticker, setTicker] = useState("AAPL");
  const [start, setStart] = useState("2022-01-01");
  const [data, setData] = useState<StockRecord[]>([]);
  const [stats, setStats] = useState<Record<string, number> | null>(null);
  const [loading, setLoading] = useState(false);

  const handleFetch = async () => {
    setLoading(true);
    try {
      const res = await fetchStock({ ticker, start });
      setData(res.data.data);
      setStats(res.data.stats);
    } catch {
      message.error("获取数据失败，请检查股票代码");
    }
    setLoading(false);
  };

  const chartOption = {
    tooltip: { trigger: "axis" as const },
    legend: { data: ["K线", "MA20", "Volume"] },
    xAxis: { type: "category" as const, data: data.map((d) => d.date) },
    yAxis: [
      { type: "value" as const, name: "价格" },
      { type: "value" as const, name: "成交量", splitLine: { show: false } },
    ],
    dataZoom: [{ type: "slider" as const, start: 70, end: 100 }],
    series: [
      {
        name: "K线",
        type: "candlestick",
        data: data.map((d) => [d.Open, d.Close, d.Low, d.High]),
      },
      {
        name: "Volume",
        type: "bar",
        yAxisIndex: 1,
        data: data.map((d) => d.Volume),
        itemStyle: { opacity: 0.3 },
      },
    ],
  };

  return (
    <Card title={`${ticker} 股票数据`} className="panel-card">
      <div className="panel-controls">
        <Input
          placeholder="股票代码"
          value={ticker}
          onChange={(e) => setTicker(e.target.value.toUpperCase())}
          style={{ width: 120 }}
        />
        <Input
          type="date"
          value={start}
          onChange={(e) => setStart(e.target.value)}
          style={{ width: 160 }}
        />
        <Button type="primary" onClick={handleFetch} loading={loading}>
          查询
        </Button>
      </div>

      <Spin spinning={loading}>
        {data.length > 0 ? (
          <ReactECharts option={chartOption} style={{ height: 400 }} />
        ) : (
          <div className="panel-empty">输入股票代码与时间后点击查询</div>
        )}
        {stats && (
          <Descriptions bordered size="small" column={4} style={{ marginTop: 16 }}>
            <Descriptions.Item label="当前价格">{stats.current_price}</Descriptions.Item>
            <Descriptions.Item label="52周最高">{stats.high_52w}</Descriptions.Item>
            <Descriptions.Item label="52周最低">{stats.low_52w}</Descriptions.Item>
            <Descriptions.Item label="总收益率">{(stats.total_return * 100).toFixed(2)}%</Descriptions.Item>
            <Descriptions.Item label="日均收益">{(stats.mean_return * 100).toFixed(4)}%</Descriptions.Item>
            <Descriptions.Item label="波动率">{(stats.std_return * 100).toFixed(4)}%</Descriptions.Item>
            <Descriptions.Item label="偏度">{stats.skewness}</Descriptions.Item>
            <Descriptions.Item label="峰度">{stats.kurtosis}</Descriptions.Item>
          </Descriptions>
        )}
      </Spin>
    </Card>
  );
}
