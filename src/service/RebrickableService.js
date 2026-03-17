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

const RebrickableService = {
  /**
   * 取得所有 LEGO 主題分類
   * 用途：創作者上架 MOC 時選擇主題標籤
   */
  async getThemes() {
    const response = await axios.get(`${API_URL}/rebrickable/themes`);
    return response.data.results;
  },

  /**
   * 取得單一主題詳情
   * @param {number} themeId
   */
  async getTheme(themeId) {
    const response = await axios.get(
      `${API_URL}/rebrickable/themes/${themeId}`
    );
    return response.data;
  },

  /**
   * 搜尋 LEGO 官方 Sets
   * 用途：創作者上架時，搜尋 MOC 的基礎 Set
   * @param {Object} params - { search, theme_id, min_year, max_year, min_parts, max_parts, page, page_size }
   */
  async searchSets(params = {}) {
    const response = await axios.get(`${API_URL}/rebrickable/sets`, {
      params,
    });
    return response.data;
  },

  /**
   * 取得單一官方 Set 的詳細資料（名稱、圖片、年份、零件數、主題）
   * @param {string} setNum - 例如 "75192-1"
   */
  async getSet(setNum) {
    const response = await axios.get(
      `${API_URL}/rebrickable/sets/${setNum}`
    );
    return response.data;
  },

  /**
   * 取得 Set 的完整零件清單
   * 用途：MOC 詳情頁展示所需零件
   * @param {string} setNum
   * @param {number} page
   */
  async getSetParts(setNum, page = 1) {
    const response = await axios.get(
      `${API_URL}/rebrickable/sets/${setNum}/parts`,
      { params: { page, page_size: 20 } }
    );
    return response.data;
  },

  /**
   * 取得以此 Set 為基礎的 MOC Alternate Builds
   * @param {string} setNum
   */
  async getAlternateBuilds(setNum) {
    const response = await axios.get(
      `${API_URL}/rebrickable/sets/${setNum}/alternates`
    );
    return response.data;
  },
};

export default RebrickableService;
