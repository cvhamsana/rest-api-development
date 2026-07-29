from flask import request, jsonify
from models import db, Student
from validation import validate_student


def register_routes(app):

    # -------------------------------
    # HOME
    # -------------------------------
    @app.route("/")
    def home():
        return jsonify({
            "message": "Welcome to Student REST API"
        })

    # -------------------------------
    # GET ALL STUDENTS
    # -------------------------------
    @app.route("/students", methods=["GET"])
    def get_students():

        students = Student.query.all()

        return jsonify([
            student.to_dict()
            for student in students
        ]), 200

    # -------------------------------
    # GET SINGLE STUDENT
    # -------------------------------
    @app.route("/students/<int:id>", methods=["GET"])
    def get_student(id):

        student = Student.query.get(id)

        if not student:
            return jsonify({
                "error": "Student not found"
            }), 404

        return jsonify(student.to_dict()), 200

    # -------------------------------
    # ADD STUDENT
    # -------------------------------
    @app.route("/students", methods=["POST"])
    def add_student():

        data = request.get_json()

        errors = validate_student(data)

        if errors:
            return jsonify(errors), 400

        try:

            student = Student(
                name=data["name"],
                age=data["age"],
                course=data["course"],
                email=data["email"]
            )

            db.session.add(student)
            db.session.commit()

            return jsonify({
                "message": "Student Added Successfully",
                "student": student.to_dict()
            }), 201

        except Exception as e:

            db.session.rollback()

            return jsonify({
                "error": str(e)
            }), 400

    # -------------------------------
    # UPDATE STUDENT
    # -------------------------------
    @app.route("/students/<int:id>", methods=["PUT"])
    def update_student(id):

        student = Student.query.get(id)

        if not student:
            return jsonify({
                "error": "Student not found"
            }), 404

        data = request.get_json()

        errors = validate_student(data)

        if errors:
            return jsonify(errors), 400

        student.name = data["name"]
        student.age = data["age"]
        student.course = data["course"]
        student.email = data["email"]

        db.session.commit()

        return jsonify({
            "message": "Student Updated Successfully",
            "student": student.to_dict()
        }), 200

    # -------------------------------
    # DELETE STUDENT
    # -------------------------------
    @app.route("/students/<int:id>", methods=["DELETE"])
    def delete_student(id):

        student = Student.query.get(id)

        if not student:
            return jsonify({
                "error": "Student not found"
            }), 404

        db.session.delete(student)
        db.session.commit()

        return jsonify({
            "message": "Student Deleted Successfully"
        }), 200