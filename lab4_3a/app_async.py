import time
from celery import Celery
from flask import Flask, jsonify

app = Flask(__name__)

# 設定 Celery 連接本機 Redis
app.config["CELERY_BROKER_URL"] = "redis://localhost:6379/0"
app.config["CELERY_RESULT_BACKEND"] = "redis://localhost:6379/0"

celery = Celery(app.name, broker=app.config["CELERY_BROKER_URL"])
celery.conf.update(app.config)


@celery.task
def simulated_ai_task():
    print("🤖 [Celery Worker] 開始執行耗時 5 秒的 AI 運算...", flush=True)
    time.sleep(5)
    print("✅ [Celery Worker] AI 運算執行完畢！", flush=True)
    return "任務完成"


@app.route("/sync")
def sync_api():
    time.sleep(5)
    return jsonify({"status": "success", "message": "同步處理完成 (卡了 5 秒)"}), 200


@app.route("/async")
def async_api():
    simulated_ai_task.delay()
    return jsonify({"status": "accepted", "message": "任務已交由背景處理 (瞬間回傳)"}), 202


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
