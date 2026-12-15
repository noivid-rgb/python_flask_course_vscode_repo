from flask import Flask


# 建立 Flask 應用程式實例，名稱必須是 app，以配合 gunicorn run:app
app = Flask(__name__)




# 設定首頁路由
@app.route('/')
def home():
    return """
    <h1>Hello, Render! 🚀</h1>
    <p>太棒了！這是我成功部署的第一個雲端網頁！</p>
    <p>CI/CD 自動部署測試成功！</p>
    """




# 讓程式可以在本地端測試執行
if __name__ == '__main__':
    app.run(debug=True)
