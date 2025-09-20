from flask_restful import Resource
from flask import request
from services import StudentService
from models import db

class StudentListResource(Resource):
    def get(self):
        students = StudentService.get_all()
        return [student.to_dict() for student in students], 200

    def post(self):
        try:
            data = request.get_json()
            if 'name' not in data or 'email' not in data:
                return {"message": "Name and email are required"}, 400
            student = StudentService.create(data)
            return student.to_dict(), 201
        except Exception as e:
            db.session.rollback()
            return {"error": "Unexpected error occurred", "details": str(e)}, 500
    

class StudentResource(Resource):
    def get(self, student_id):
        student = StudentService.get_by_id(student_id)
        if not student:
            return {"message": "Student not found"}, 404
        return student.to_dict(), 200
