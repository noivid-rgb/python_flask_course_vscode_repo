import time
import requests

print("=== 測試 1：一般方式呼叫 API (體驗卡住 5 秒) ===")
start_time = time.time()
response = requests.get("http://127.0.0.1:5000/sync")
end_time = time.time()
print(f"狀態碼: {response.status_code}")
print(f"回應內容: {response.json()}")
print(f"⏱️ 總共耗時: {end_time - start_time:.2f} 秒\n")

print("=== 測試 2：非同步 API (體驗瞬間回傳的快感) ===")
start_time = time.time()
response = requests.get("http://127.0.0.1:5000/async")
end_time = time.time()
print(f"狀態碼: {response.status_code}")
print(f"回應內容: {response.json()}")
print(f"⏱️ 總共耗時: {end_time - start_time:.2f} 秒\n")

print("請等待 6 秒鐘，觀察 Celery Worker 終端機輸出...")
time.sleep(6)
