# Lab 3.1b：部門與員工一對多關聯

from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///lab3_1b.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# 1. 定義「一」的一方：Department
class Department(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False, unique=True)
    # 虛擬關聯屬性：可直接透過 dept.employees 取得該部門所有員工
    employees = db.relationship("Employee", backref="department", lazy=True)

    def __repr__(self):
        return f"<Department(id={self.id}, name='{self.name}')>"


# 2. 定義「多」的一方：Employee
class Employee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    department_id = db.Column(db.Integer, db.ForeignKey("department.id"), nullable=False)

    def __repr__(self):
        return f"<Employee(id={self.id}, name='{self.name}', dept_id={self.department_id})>"


if __name__ == "__main__":
    with app.app_context():
        db.drop_all()
        db.create_all()

        # 3. 建立測試資料
        it_dept = Department(name="資訊部 (IT)")
        hr_dept = Department(name="人力資源部 (HR)")

        alice = Employee(name="Alice", department=it_dept)
        bob = Employee(name="Bob", department=it_dept)
        charlie = Employee(name="Charlie", department=hr_dept)

        db.session.add_all([it_dept, hr_dept, alice, bob, charlie])
        db.session.commit()

        # 4. 查詢並透過 dept.employees 印出員工姓名
        print("=== Lab 3.1b 查詢測試開始 ===")
        target_dept = Department.query.filter_by(name="資訊部 (IT)").first()
        if target_dept:
            print(f"已找到部門：{target_dept.name}")
            print("該部門員工名單如下：")
            for emp in target_dept.employees:
                print(f" - {emp.name}")
        else:
            print("找不到該部門")