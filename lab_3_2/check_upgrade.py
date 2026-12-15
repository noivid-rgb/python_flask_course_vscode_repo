import sys
if 'app' in sys.modules:
    del sys.modules['app']

from app import app, db, User

with app.app_context():
    print("--- Upgrade 後的資料庫狀態 ---")
    for u in User.query.all():
        print(f"ID: {u.id}, Name: {u.name}, Phone: {u.phone_number}")

