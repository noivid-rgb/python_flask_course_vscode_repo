# 1. 選擇輕量級的 Python 3.10 作為基底
FROM python:3.10-slim


# 2. 設定容器內的工作目錄
WORKDIR /app


# 3. 先複製 requirements.txt 並安裝套件 (利用 Docker 快取機制加速未來建置)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt


# 4. 複製專案的所有程式碼到容器內
COPY . .


# 5. 宣告容器將使用的 Port (僅為標示作用)
EXPOSE 5000


# 6. 啟動指令：使用 Gunicorn 啟動 Flask 應用
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "run:app"]
