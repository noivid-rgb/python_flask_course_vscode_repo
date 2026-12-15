import json
from flask import Flask, request, jsonify
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity

app = Flask(__name__)

# ==========================================
# 1. JWT 設定與初始化
# ==========================================
# 設定 JWT 密鑰 (Secret Key)，長度建議超過 32 bytes 以免出現警告
app.config["JWT_SECRET_KEY"] = "my-super-secret-key-for-vscode-1234567890"
jwt = JWTManager(app)

# 模擬資料庫中的使用者帳密
MOCK_DB_USER = "student"
MOCK_DB_PASS = "123456"

# ==========================================
# 2. 實作登入 API (獲取 Token)
# ==========================================
@app.route('/login', methods=['POST'])
def login():
    username = request.json.get("username", None)
    password = request.json.get("password", None)

    if username != MOCK_DB_USER or password != MOCK_DB_PASS:
        return jsonify({"msg": "帳號或密碼錯誤"}), 401

    # 驗證成功，核發 JWT (電子房卡)
    access_token = create_access_token(identity=username)
    return jsonify(msg="登入成功", access_token=access_token)

# ==========================================
# 3. 實作受保護的 API (需要 Token 才能訪問)
# ==========================================
@app.route('/profile', methods=['GET'])
@jwt_required()
def profile():
    current_user = get_jwt_identity()
    return jsonify(
        msg="成功訪問受保護的資料！",
        user_info={
            "username": current_user,
            "role": "VIP_Student"
        }
    ), 200


# ==========================================
# 🧪 在 VS Code 終端機進行測試 (模擬 Postman 行為)
# ==========================================
if __name__ == '__main__':
    print("--- 🚀 開始測試 Lab 2.2a (模擬 Postman) ---")

    with app.test_client() as client:
        # 【測試 A】不帶 Token 直接硬闖 /profile
        print("\n[測試 A] 不帶 Token 訪問 /profile (預期失敗):")
        res_fail = client.get('/profile')
        print(f"狀態碼: {res_fail.status_code}")
        print(f"回應內容: {res_fail.get_json()}")

        # 【測試 B】模擬前端呼叫 /login 進行登入
        print("\n[測試 B] 呼叫 /login 進行登入並取得 Token:")
        res_login = client.post('/login', json={"username": "student", "password": "123456"})
        login_data = res_login.get_json()
        token = login_data.get("access_token")
        print(f"狀態碼: {res_login.status_code}")
        print(f"成功取得 Token: {token[:30]}... (為節省空間省略後續字串)")

        # 【測試 C】模擬 Postman 在 Headers 加入 Authorization: Bearer <Token>
        print("\n[測試 C] 將 Token 放入 Headers 再次訪問 /profile (預期成功):")
        headers = {
            "Authorization": f"Bearer {token}"
        }
        res_success = client.get('/profile', headers=headers)
        print(f"狀態碼: {res_success.status_code}")
        print(f"回應內容:\n{json.dumps(res_success.get_json(), indent=2, ensure_ascii=False)}")
