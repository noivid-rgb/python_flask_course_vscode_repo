from flask import Flask, session

app = Flask(__name__)
# 【重要】設定 secret_key，Session 必須靠它來加密簽名 Cookie
app.secret_key = 'my_super_secret_key_for_lab24'

# 1. 網頁訪問計數器路由
@app.route('/')
def index():
    if 'visits' in session:
        session['visits'] += 1
    else:
        session['visits'] = 1

    return f"""
        <h2>網頁訪問計數器</h2>
        <p>您已經訪問/重新整理這個網頁 <strong>{session['visits']}</strong> 次了！</p>
        <a href="/reset">點此重設計數器</a>
    """

# 2. 重設計數器路由
@app.route('/reset')
def reset():
    session.clear()
    return """
        <h2>計數器已歸零！Session 已清除。</h2>
        <a href="/">回到首頁繼續計數</a>
    """

if __name__ == '__main__':
    print("=" * 50)
    print("👉 請在瀏覽器開啟以下網址來測試你的 Flask 網頁：")
    print("http://127.0.0.1:5000")
    print("=" * 50)
    app.run(host='127.0.0.1', port=5000, debug=True)
