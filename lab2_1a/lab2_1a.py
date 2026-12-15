from flask import Flask, jsonify, request

app = Flask(__name__)

# 模擬一個簡單的資料庫
mock_db = {
    1: {"title": "學習 Flask", "content": "這是一篇好文章"},
    2: {"title": "RESTful API 指南", "content": "API 設計原則"}
}

# ==========================================
# ❌ 舊式寫法 (不規範的 API - 僅供對照，不執行)
# @app.route('/get_all_articles', methods=['GET'])
# @app.route('/update_article', methods=['POST'])
# @app.route('/delete_article?id=1', methods=['GET'])
# ==========================================

# ===============================
# ✅ Lab 2.1a 任務：重構為 RESTful API
# ===============================

# 1. 取得所有文章 (GET)
@app.route('/api/v1/articles', methods=['GET'])
def get_all_articles():
    return jsonify({"status": "success", "data": mock_db})

# 2. 取得單一文章 (GET)
@app.route('/api/v1/articles/<int:id>', methods=['GET'])
def get_article(id):
    article = mock_db.get(id)
    if article:
        return jsonify({"status": "success", "data": article})
    return jsonify({"status": "error", "message": "找不到文章"}), 404

# 3. 更新文章 (PUT)
@app.route('/api/v1/articles/<int:id>', methods=['PUT'])
def update_article(id):
    if id in mock_db:
        update_data = request.get_json()
        if update_data:
            mock_db[id].update(update_data)
        return jsonify({"status": "success", "message": f"文章 {id} 更新成功！", "updated_data": mock_db[id]})
    return jsonify({"status": "error", "message": "找不到文章"}), 404

# 4. 刪除文章 (DELETE)
@app.route('/api/v1/articles/<int:id>', methods=['DELETE'])
def delete_article(id):
    if id in mock_db:
        del mock_db[id]  # 從字典中刪除該筆資料
        return jsonify({"status": "success", "message": f"文章 {id} 刪除成功！"})
    return jsonify({"status": "error", "message": "找不到文章"}), 404


# =======================================
# 🧪 在 Postman 進行測試
# =======================================

if __name__ == '__main__':
    app.run(debug=True)
