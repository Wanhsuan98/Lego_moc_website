FROM python:3.11-slim

# 設定工作目錄
WORKDIR /app

# 複製目前資料夾（即 backend/ 下的所有內容）到容器
COPY . .

# 安裝依賴
RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 8000

# 啟動應用程式
CMD ["gunicorn", "-w", "4", "-k", "uvicorn.workers.UvicornWorker", "main:app", "--bind", "0.0.0.0:8000"]
