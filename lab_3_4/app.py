from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from marshmallow import Schema, fields, validate, ValidationError

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///lab3_4.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    price = db.Column(db.Float, nullable=False)


class ProductSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(
        required=True, error_messages={"required": "產品名稱是必填的。"}
    )
    price = fields.Float(
        required=True, validate=validate.Range(min=0.01, error="價格必須大於 0。")
    )


with app.app_context():
    db.create_all()


@app.errorhandler(ValidationError)
def handle_validation_error(error):
    response = {
        "status": "error",
        "message": "資料驗證失敗",
        "errors": error.messages,
    }
    return jsonify(response), 400


@app.route("/api/products", methods=["POST"])
def create_product():
    json_data = request.get_json(silent=True)
    if not json_data:
        return jsonify({"status": "error", "message": "沒有提供輸入資料"}), 400

    # 直接呼叫 load()，發生 ValidationError 會自動交由全域 errorhandler 處理
    valid_data = ProductSchema().load(json_data)

    new_product = Product(**valid_data)
    db.session.add(new_product)
    db.session.commit()

    return jsonify(ProductSchema().dump(new_product)), 201


if __name__ == "__main__":
    app.run(debug=True, port=5000)