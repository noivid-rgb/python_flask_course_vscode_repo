# Lab 3.1c：學生與課程多對多關聯

from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///lab3_1c.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# 步驟 2：建立「選課名冊」關聯表（Association Table）
student_course = db.Table(
    "student_course",
    db.Column("student_id", db.Integer, db.ForeignKey("student.id"), primary_key=True),
    db.Column("course_id", db.Integer, db.ForeignKey("course.id"), primary_key=True),
)


class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    courses = db.relationship(
        "Course", secondary=student_course, backref="students", lazy=True
    )

    def __repr__(self):
        return f"<Student(id={self.id}, name='{self.name}')>"


class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)

    def __repr__(self):
        return f"<Course(id={self.id}, name='{self.name}')>"


if __name__ == "__main__":
    # 步驟 3：建立資料表並加入測試資料
    with app.app_context():
        db.drop_all()
        db.create_all()

        alice = Student(name="Alice")
        bob = Student(name="Bob")

        python_course = Course(name="Python")
        db_course = Course(name="資料庫")

        # Alice 選修「Python」與「資料庫」；Bob 只選修「Python」
        alice.courses.append(python_course)
        alice.courses.append(db_course)
        bob.courses.append(python_course)

        db.session.add_all([alice, bob, python_course, db_course])
        db.session.commit()
        print("資料建立與關聯設定完成！")

    # 步驟 4：執行雙向查詢練習
    with app.app_context():
        alice = Student.query.filter_by(name="Alice").first()
        python_course = Course.query.filter_by(name="Python").first()

        print("\n--- 查詢練習結果 ---")
        print(f"\n{alice.name} 修的課程有：")
        for c in alice.courses:
            print(f"- {c.name}")

        print(f"\n修了 {python_course.name} 的學生有：")
        for s in python_course.students:
            print(f"- {s.name}")