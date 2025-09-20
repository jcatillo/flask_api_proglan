from models import Student, db


class StudentRepository:
    @staticmethod
    def find_all():
        return Student.query.all()

    @staticmethod
    def find_by_id(student_id):
        return Student.query.get(student_id)

    @staticmethod
    def save(student):
        db.session.add(student)
        db.session.commit()
        return student
