from app import app

client = app.test_client()

print("--- 測試 1：成功的請求 (價格 > 0) ---")
res1 = client.post("/api/products", json={"name": "高級咖啡豆", "price": 450.0})
print("狀態碼:", res1.status_code)
print("回傳結果:", res1.get_json(), "\n")

print("--- 測試 2：失敗的請求 (價格 <= 0) ---")
res2 = client.post("/api/products", json={"name": "免費試用品", "price": 0})
print("狀態碼:", res2.status_code)
print("回傳結果:", res2.get_json(), "\n")

print("--- 測試 3：失敗的請求 (缺少必填欄位) ---")
res3 = client.post("/api/products", json={"price": 100})
print("狀態碼:", res3.status_code)
print("回傳結果:", res3.get_json())
