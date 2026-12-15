# 執行 downgrade 復原並驗證資料表欄位（貼入 Colab Cell 7）
# python -m flask --app app db downgrade
import sqlite3
import pandas as pd

conn = sqlite3.connect('instance/app.db')
print("--- Downgrade 後的資料表內容 ---")
df = pd.read_sql_query("SELECT * FROM user", conn)
print(df)
conn.close()