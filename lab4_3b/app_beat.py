from celery import Celery

app = Celery("my_tasks", broker="redis://localhost:6379/0")


@app.task
def check_unread_messages():
    print("檢查是否有未回覆的客服訊息...", flush=True)
    return "檢查完畢"


app.conf.beat_schedule = {
    "check-messages-every-60-seconds": {
        "task": "app_beat.check_unread_messages",
        "schedule": 60.0,
    },
}

app.conf.timezone = "Asia/Hong_Kong"
