from flask import Flask
import redis


app = Flask(__name__)
# 連接到名為 'redis' 的服務 (對應 docker-compose.yml 中的服務名稱)
cache = redis.Redis(host='redis', port=6379)




@app.route('/')
def hello():
    # 每次造訪，將 Redis 中的 'hits' 鍵值加 1
    count = cache.incr('hits')
    return f'Hello World! 網頁已被瀏覽 {count} 次。\n'




if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
