import axios from "axios";

// 優先使用環境變數，若無則使用本地地址
const API_URL = (process.env.VUE_APP_API_URL && process.env.VUE_APP_API_URL !== "undefined")
  ? process.env.VUE_APP_API_URL
  : "http://localhost:8000/api";

class AuthService {
  async login(username, password) {
    try {
      console.log("Sending login request to backend...");
      const response = await axios.post(`${API_URL}/login`, {
        username,
        password,
      });

      if (response.data.success) {
        localStorage.setItem("user", JSON.stringify(response.data.user));
        return response.data.user;
      } else {
        throw new Error(response.data.message || "登入失敗");
      }
    } catch (error) {
      const errorMsg = error.response?.data?.detail || error.message || "登入失敗";
      console.error("Login error:", errorMsg);
      throw new Error(errorMsg);
    }
  }

  async signup(userData) {
    try {
      console.log("Sending signup request to backend...");
      const response = await axios.post(`${API_URL}/signup`, userData);
      return response.data;
    } catch (error) {
      const errorMsg = error.response?.data?.detail || error.message || "註冊失敗";
      throw new Error(errorMsg);
    }
  }

  logout() {
    localStorage.removeItem("user");
  }

  getCurrentUser() {
    return JSON.parse(localStorage.getItem("user"));
  }
}

export default new AuthService();
