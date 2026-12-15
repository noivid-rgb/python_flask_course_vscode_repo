# Lab 3.1a：商品資料表 CRUD 與折扣更新

from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
# 改用本機檔案資料庫（如需用記憶體模式，可改為 'sqlite:///:memory:'）
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///lab3_1a.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# 任務 1：定義 Product 模型（包含 id, name, price）
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    price = db.Column(db.Float, nullable=False)

    def __repr__(self):
        return f"<Product(id={self.id}, name='{self.name}', price={self.price})>"


if __name__ == "__main__":
    with app.app_context():
        # 確保重複執行腳本時唔會撞舊資料
        db.drop_all()
        db.create_all()
        print("--- 資料表建立完成 ---")

        # 任務 2：新增 3 個商品（有大於 100 亦有小於等於 100）
        p1 = Product(name="蘋果", price=50.0)
        p2 = Product(name="高級耳機", price=150.0)
        p3 = Product(name="機械鍵盤", price=200.0)
        db.session.add_all([p1, p2, p3])
        db.session.commit()
        print("\n--- 成功新增 3 個商品 ---")
        print("目前資料庫中的商品：", Product.query.all())

        # 任務 3 & 4：查詢價格大於 100 的商品並打 9 折
        expensive_products = Product.query.filter(Product.price > 100).all()
        print(f"\n--- 找到 {len(expensive_products)} 個價格大於 100 的商品，準備打折 ---")
        for product in expensive_products:
            print(f"  更新前: {product.name} 價格為 {product.price}")
            product.price = round(product.price * 0.9, 2)
            print(f"  更新後: {product.name} 價格為 {product.price}")

        # 任務 5：提交到資料庫
        db.session.commit()
        print("\n--- 折扣更新已提交到資料庫 ---")

        # 驗證最終結果
        print("\n--- 最終資料庫中的商品狀態 ---")
        for p in Product.query.all():
            print(p)