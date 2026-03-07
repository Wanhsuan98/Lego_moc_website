# 使用官方 Python 輕量版映像檔
FROM python:3.11-slim

# 設定工作目錄
WORKDIR /app

# 複製依賴清單
COPY backend/requirements.txt ./

# 安裝依賴
RUN pip install --no-cache-dir -r requirements.txt

# 複製後端程式碼
COPY backend/ .

EXPOSE 8000

# 啟動應用程式
CMD ["gunicorn", "-w", "4", "-k", "uvicorn.workers.UvicornWorker", "main:app", "--bind", "0.0.0.0:8000"]
