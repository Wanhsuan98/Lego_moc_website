import { defineStore } from "pinia";
import MOCService from "../service/MOCService";

export const useProductsStore = defineStore("products", {
  state: () => ({
    products: [],   // MOC 列表
    loading: false,
    error: null,
  }),

  getters: {
    getProduct: (state) => (id) => {
      return state.products.find((p) => p.id === id);
    },
  },

  actions: {
    /**
     * 從後端載入 MOC 列表
     * @param {Object} params - 篩選條件 { search, theme_id, min_price, max_price }
     */
    async fetchProducts(params = {}) {
      this.loading = true;
      this.error = null;
      try {
        const data = await MOCService.getMOCs(params);
        this.products = data;
      } catch (e) {
        this.error = e.message || "載入失敗";
        console.error("fetchProducts error:", e);
      } finally {
        this.loading = false;
      }
    },

    /**
     * 清除列表（切換頁面時使用）
     */
    clearProducts() {
      this.products = [];
      this.error = null;
    },
  },
});
