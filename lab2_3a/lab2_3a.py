import threading
import time
import requests
from flask import Flask, request, jsonify
from werkzeug.serving import make_server

# =================================
# 1. Flask 應用程式與 API 實作
# =================================
app = Flask(__name__)

# 使用 Python 字典模擬資料庫，格式為: {"username": "password"}
users_db = {}

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    if not data or 'username' not in data or 'password' not in data:
        return jsonify({"error": "請提供 username 和 password"}), 400

    username = data['username']
    password = data['password']

    # 防呆機制 1: 帳號不可重複
    if username in users_db:
        return jsonify({"error": "帳號已被註冊"}), 400

    # 防呆機制 2: 密碼長度需大於 8 碼
    if len(password) <= 8:
        return jsonify({"error": "密碼長度必須大於 8 碼"}), 400

    users_db[username] = password
    return jsonify({"message": f"用戶 {username} 註冊成功！"}), 201

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    if not data or 'username' not in data or 'password' not in data:
        return jsonify({"error": "請提供 username 和 password"}), 400

    username = data['username']
    password = data['password']

    if username in users_db and users_db[username] == password:
        return jsonify({"message": "登入成功！"}), 200
    else:
        return jsonify({"error": "帳號或密碼錯誤"}), 401


# =================================
# 2. 在背景執行 Flask 伺服器的設定
# =================================
class ServerThread(threading.Thread):
    def __init__(self, app):
        threading.Thread.__init__(self)
        self.server = make_server('127.0.0.1', 5000, app)
        self.ctx = app.app_context()
        self.ctx.push()

    def run(self):
        self.server.serve_forever()

    def shutdown(self):
        self.server.shutdown()
# =======================================
# 🧪 在 Postman 進行測試
# =======================================

if __name__ == '__main__':
    app.run(debug=True)


# ==========================================
# 3. 啟動伺服器並模擬前端發送請求進行測試
# ==========================================
if __name__ == '__main__':
    server = ServerThread(app)
    server.start()
    time.sleep(1)  # 等待伺服器啟動

    if server.is_alive():
        print("🟢 背景伺服器 (ServerThread) 目前正在正常運行中！")
    else:
        print("🔴 伺服器已經停止或者未啟動。")

    BASE_URL = 'http://127.0.0.1:5000'
    print("--- 開始測試 API ---")

    # 測試 1: 註冊失敗 (密碼太短)
    print("\n[測試 1] 註冊帳號 (密碼太短):")
    res = requests.post(f'{BASE_URL}/register', json={"username": "alice", "password": "123"})
    print(f"狀態碼: {res.status_code}, 回應: {res.json()}")

    # 測試 2: 註冊成功
    print("\n[測試 2] 註冊帳號 (符合規則):")
    res = requests.post(f'{BASE_URL}/register', json={"username": "alice", "password": "securepassword123"})
    print(f"狀態碼: {res.status_code}, 回應: {res.json()}")

    # 測試 3: 註冊失敗 (帳號重複)
    print("\n[測試 3] 註冊帳號 (帳號重複):")
    res = requests.post(f'{BASE_URL}/register', json={"username": "alice", "password": "anotherpassword"})
    print(f"狀態碼: {res.status_code}, 回應: {res.json()}")

    # 測試 4: 登入失敗 (密碼錯誤)
    print("\n[測試 4] 登入帳號 (密碼錯誤):")
    res = requests.post(f'{BASE_URL}/login', json={"username": "alice", "password": "wrongpassword"})
    print(f"狀態碼: {res.status_code}, 回應: {res.json()}")

    # 測試 5: 登入成功
    print("\n[測試 5] 登入帳號 (正確密碼):")
    res = requests.post(f'{BASE_URL}/login', json={"username": "alice", "password": "securepassword123"})
    print(f"狀態碼: {res.status_code}, 回應: {res.json()}")

    print(f"\n目前資料庫狀態: {users_db}")

    # 測試完畢，關閉伺服器
    server.shutdown()
