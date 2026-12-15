from app import app, db, User

with app.app_context():
    if User.query.count() == 0:
        user1 = User(name="Alice")
        user2 = User(name="Bob")
        db.session.add_all([user1, user2])
        db.session.commit()

    print("目前資料庫中的使用者：")
    for u in User.query.all():
        print(f"ID: {u.id}, Name: {u.name}")