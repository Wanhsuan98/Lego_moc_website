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

// ── Axios 攔截器：自動在每個 request 帶上 JWT Token ─────────────────────────
axios.interceptors.request.use((config) => {
  const token = localStorage.getItem("access_token");
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// ── Axios 攔截器：Token 過期時自動登出 ───────────────────────────────────────
axios.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token 無效或過期，清除登入狀態
      localStorage.removeItem("access_token");
      localStorage.removeItem("user");
    }
    return Promise.reject(error);
  }
);

class AuthService {
  async login(username, password) {
    try {
      const response = await axios.post(`${API_URL}/login`, {
        username,
        password,
      });

      const { access_token, user } = response.data;

      // 分開存 token 和 user 資訊
      localStorage.setItem("access_token", access_token);
      localStorage.setItem("user", JSON.stringify(user));

      return user;
    } catch (error) {
      const errorMsg =
        error.response?.data?.detail || error.message || "登入失敗";
      console.error("Login error:", errorMsg);
      throw new Error(errorMsg);
    }
  }

  async signup(userData) {
    try {
      const response = await axios.post(`${API_URL}/signup`, userData);
      return response.data;
    } catch (error) {
      const errorMsg =
        error.response?.data?.detail || error.message || "註冊失敗";
      throw new Error(errorMsg);
    }
  }

  logout() {
    localStorage.removeItem("access_token");
    localStorage.removeItem("user");
  }

  getCurrentUser() {
    return JSON.parse(localStorage.getItem("user"));
  }

  isLoggedIn() {
    return !!localStorage.getItem("access_token");
  }

  getToken() {
    return localStorage.getItem("access_token");
  }
}

export default new AuthService();
