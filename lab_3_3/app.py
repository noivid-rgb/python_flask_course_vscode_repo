# Lab 3.3：Marshmallow 驗證與序列化 POST API

from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from marshmallow import Schema, fields, validate, ValidationError

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///lab3_3.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    price = db.Column(db.Float, nullable=False)


class ProductSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1))
    price = fields.Float(
        required=True, validate=validate.Range(min=0, min_inclusive=False)
    )


product_schema = ProductSchema()

with app.app_context():
    db.create_all()


@app.route("/api/products", methods=["POST"])
def create_product():
    json_data = request.get_json(silent=True)
    if not json_data:
        return jsonify({"message": "沒有提供輸入資料"}), 400

    # [步驟 A：數據驗證]
    try:
        valid_data = product_schema.load(json_data)
    except ValidationError as err:
        return jsonify(err.messages), 400

    # [步驟 B：存入資料庫]
    new_product = Product(name=valid_data["name"], price=valid_data["price"])
    db.session.add(new_product)
    db.session.commit()

    # [步驟 C：數據序列化]
    result = product_schema.dump(new_product)
    return jsonify(result), 201


if __name__ == "__main__":
    app.run(debug=True, port=5000)
