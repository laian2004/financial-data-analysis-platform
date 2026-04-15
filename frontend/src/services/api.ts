import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL ?? "/api",
  timeout: 30000,
});

export interface StockRequest {
  ticker: string;
  start?: string;
  end?: string;
  interval?: string;
}

export interface IndicatorRequest {
  ticker: string;
  start?: string;
  end?: string;
  indicators?: string[];
}

export interface CorrelationRequest {
  tickers: string[];
  start?: string;
  end?: string;
  method?: string;
}

export const fetchStock = (req: StockRequest) => api.post("/stock", req);
export const fetchIndicators = (req: IndicatorRequest) => api.post("/indicators", req);
export const fetchCorrelation = (req: CorrelationRequest) => api.post("/correlation", req);
export const fetchPCA = (req: { tickers: string[]; start?: string; n_components?: number }) =>
  api.post("/pca", req);
export const fetchRisk = (req: StockRequest) => api.post("/risk", req);
export const searchTicker = (q: string) => api.get("/search", { params: { q } });

export default api;
