import axios from "axios";

const getApiUrl = () => {
  let envUrl = import.meta.env.VITE_API_URL;
  if (!envUrl || envUrl === "undefined" || !envUrl.startsWith("http")) {
    return "http://localhost:8000/api";
  }
  envUrl = envUrl.replace(/\/$/, "");
  return envUrl.toLowerCase().endsWith("/api") ? envUrl : `${envUrl}/api`;
};

const API_URL = getApiUrl();

const MOCService = {
  /**
   * 取得 MOC 列表
   * @param {Object} params - 篩選條件 { search, theme_id, min_price, max_price, creator_id, skip, limit }
   */
  async getMOCs(params = {}) {
    const response = await axios.get(`${API_URL}/mocs`, { params });
    return response.data;
  },

  /**
   * 取得單一 MOC 詳情
   * @param {number} id - MOC ID
   */
  async getMOC(id) {
    const response = await axios.get(`${API_URL}/mocs/${id}`);
    return response.data;
  },

  /**
   * 創作者上架新 MOC（需要登入）
   * @param {Object} mocData - { title, description, price, image_url, rb_theme_id, ... }
   */
  async createMOC(mocData) {
    const response = await axios.post(`${API_URL}/mocs`, mocData);
    return response.data;
  },

  /**
   * 更新 MOC
   * @param {number} id - MOC ID
   * @param {Object} mocData - 要更新的欄位
   */
  async updateMOC(id, mocData) {
    const response = await axios.patch(`${API_URL}/mocs/${id}`, mocData);
    return response.data;
  },

  /**
   * 下架 MOC
   * @param {number} id - MOC ID
   */
  async deleteMOC(id) {
    await axios.delete(`${API_URL}/mocs/${id}`);
  },

  /**
   * 買家對 MOC 出價
   * @param {number} mocId - MOC ID
   * @param {number|null} offerPrice - 出價金額，null 表示直接以標價購買
   */
  async placeOrder(mocId, offerPrice = null) {
    const response = await axios.post(`${API_URL}/mocs/${mocId}/orders`, {
      offer_price: offerPrice,
    });
    return response.data;
  },

  /**
   * 取得某 MOC 的所有出價
   * @param {number} mocId - MOC ID
   */
  async getOrders(mocId) {
    const response = await axios.get(`${API_URL}/mocs/${mocId}/orders`);
    return response.data;
  },
};

export default MOCService;
