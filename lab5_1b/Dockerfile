# 使用官方 Python 輕量級映像檔
FROM python:3.9-alpine


# 設定工作目錄
WORKDIR /code


# 複製 requirements.txt 並安裝套件
COPY requirements.txt requirements.txt
RUN pip install -r requirements.txt


# 複製所有程式碼到容器內
COPY . .


# 執行 Flask 應用程式
CMD ["python", "app.py"]
