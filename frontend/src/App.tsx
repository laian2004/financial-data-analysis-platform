import { Tabs, Layout, Typography } from "antd";
import StockChart from "./components/StockChart";
import IndicatorChart from "./components/IndicatorChart";
import CorrelationPanel from "./components/CorrelationPanel";

const { Header, Content } = Layout;

function App() {
  const items = [
    { key: "1", label: "股票数据", children: <StockChart /> },
    { key: "2", label: "技术指标", children: <IndicatorChart /> },
    { key: "3", label: "相关性分析", children: <CorrelationPanel /> },
  ];

  return (
    <Layout style={{ minHeight: "100vh" }}>
      <Header style={{ display: "flex", alignItems: "center" }}>
        <Typography.Title level={3} style={{ color: "#fff", margin: 0 }}>
          金融数据分析平台
        </Typography.Title>
      </Header>
      <Content style={{ padding: "24px", maxWidth: 1200, margin: "0 auto", width: "100%" }}>
        <Tabs items={items} size="large" />
      </Content>
    </Layout>
  );
}

export default App;
