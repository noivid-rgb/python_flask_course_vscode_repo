from flask import Flask, request, jsonify
from flasgger import Swagger

app = Flask(__name__)
swagger = Swagger(app)

@app.route('/login', methods=['POST'])
def login():
    """
    這是一個使用者登入的 API
    ---
    tags:
      - 登入系統
    parameters:
      - name: body
        in: body
        required: true
        description: 請輸入帳號與密碼
        schema:
          type: object
          required:
            - username
            - password
          properties:
            username:
              type: string
              description: 使用者帳號
              example: admin
            password:
              type: string
              description: 使用者密碼
              example: 123456
    responses:
      200:
        description: 登入成功
      401:
        description: 帳號或密碼錯誤
    """
    data = request.get_json()

    if not data:
        return jsonify({"msg": "請提供 JSON 格式的資料"}), 400

    username = data.get('username')
    password = data.get('password')

    if username == 'admin' and password == '123456':
        return jsonify({"msg": "登入成功！歡迎回來。"}), 200
    else:
        return jsonify({"msg": "登入失敗，帳號或密碼錯誤。"}), 401

if __name__ == '__main__':
    print("=" * 50)
    print("👉 請點擊或複製以下網址進入 Swagger UI 互動文件：")
    print("http://127.0.0.1:5000/apidocs")
    print("=" * 50)
    app.run(host='127.0.0.1', port=5000, debug=True)


## Postman http://127.0.0.1:5000/login