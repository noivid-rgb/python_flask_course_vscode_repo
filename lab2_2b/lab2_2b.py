from flask import Flask, jsonify, request
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt

# ==========================================
# 1. 初始化設定與模擬資料
# ==========================================
app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = "super-secret-key-for-lab-2-2b-1234567890"
jwt = JWTManager(app)

# 模擬資料庫中的使用者資料
MOCK_USERS = {
    "admin_alice": {"password": "123", "role": "admin"},
    "user_bob": {"password": "123", "role": "user"}
}

# ==========================================
# 2. 實作 API 路由
# ==========================================
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    user = MOCK_USERS.get(username)
    if user and user["password"] == password:
        # 將使用者的 role 放入 additional_claims 中
        access_token = create_access_token(
            identity=username,
            additional_claims={"role": user["role"]}
        )
        return jsonify(access_token=access_token), 200

    return jsonify({"msg": "帳號或密碼錯誤"}), 401

@app.route('/admin/dashboard', methods=['GET'])
@jwt_required()
def admin_dashboard():
    claims = get_jwt()
    if claims.get("role") != "admin":
        return jsonify({"msg": "權限不足 (Forbidden)：您不是管理員"}), 403

    return jsonify({"msg": "歡迎進入管理員專屬儀表板！"}), 200


# ==========================================
# 3. 測試腳本 (模擬 Postman 測試)
# ==========================================
if __name__ == '__main__':
    client = app.test_client()
    print("--- 🚀 開始測試 Lab 2.2b (RBAC 實作) ---")

    # [測試 A] 普通用戶 (user_bob) 流程
    print("\n[測試 A] 普通用戶登入並嘗試存取管理員後台：")
    res_login_user = client.post('/login', json={"username": "user_bob", "password": "123"})
    token_user = res_login_user.get_json()['access_token']
    print(f"  > 取得普通用戶 Token: {token_user[:30]}...")

    res_dashboard_user = client.get(
        '/admin/dashboard',
        headers={"Authorization": f"Bearer {token_user}"}
    )
    print(f"  > 存取 /admin/dashboard 狀態碼: {res_dashboard_user.status_code} (預期 403)")
    print(f"  > 回應內容: {res_dashboard_user.get_json()}")

    # [測試 B] 管理員 (admin_alice) 流程
    print("\n[測試 B] 管理員登入並嘗試存取管理員後台：")
    res_login_admin = client.post('/login', json={"username": "admin_alice", "password": "123"})
    login_data = res_login_admin.get_json(silent=True)

    if not login_data or 'access_token' not in login_data:
        print(f"  > ❌ 登入失敗！狀態碼: {res_login_admin.status_code}")
        print(f"  > 原始回應內容: {res_login_admin.data.decode('utf-8')}")
    else:
        token_admin = login_data['access_token']
        print(f"  > 取得管理員 Token: {token_admin[:30]}...")

        res_dashboard_admin = client.get(
            '/admin/dashboard',
            headers={"Authorization": f"Bearer {token_admin}"}
        )
        print(f"  > 存取 /admin/dashboard 狀態碼: {res_dashboard_admin.status_code} (預期 200)")
        print(f"  > 回應內容: {res_dashboard_admin.get_json()}")

    print("\n--- 🎉 測試完成 ---")
