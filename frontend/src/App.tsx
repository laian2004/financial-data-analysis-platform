import { Suspense, lazy } from "react";
import { BarChartOutlined, DotChartOutlined, FundProjectionScreenOutlined } from "@ant-design/icons";
import { Tabs, Layout, Typography, Space, Tag, Spin } from "antd";
import "./App.css";

const StockChart = lazy(() => import("./components/StockChart"));
const IndicatorChart = lazy(() => import("./components/IndicatorChart"));
const CorrelationPanel = lazy(() => import("./components/CorrelationPanel"));

const { Content } = Layout;

function App() {
  const items = [
    {
      key: "1",
      label: (
        <span>
          <BarChartOutlined /> 股票数据
        </span>
      ),
      children: <StockChart />,
    },
    {
      key: "2",
      label: (
        <span>
          <DotChartOutlined /> 技术指标
        </span>
      ),
      children: <IndicatorChart />,
    },
    {
      key: "3",
      label: (
        <span>
          <FundProjectionScreenOutlined /> 相关性分析
        </span>
      ),
      children: <CorrelationPanel />,
    },
  ];

  return (
    <Layout className="app-shell">
      <Content className="app-content">
        <section className="hero">
          <p className="hero-eyebrow">Quant Workspace</p>
          <Typography.Title level={2} className="hero-title">
            金融数据分析平台
          </Typography.Title>
          <Typography.Paragraph className="hero-subtitle">
            覆盖行情、技术指标和相关性分析的一体化工作台，支持快速迭代研究与上线交付。
          </Typography.Paragraph>
          <Space size={8} wrap>
            <Tag color="cyan">FastAPI</Tag>
            <Tag color="blue">React + Ant Design</Tag>
            <Tag color="gold">ECharts</Tag>
          </Space>
        </section>

        <section className="workspace">
          <Suspense
            fallback={
              <div className="loading-wrap">
                <Spin size="large" />
              </div>
            }
          >
            <Tabs items={items} size="large" destroyInactiveTabPane />
          </Suspense>
        </section>
      </Content>
    </Layout>
  );
}

export default App;
