from repositories import StudentRepository
from models import Student

class StudentService:
    @staticmethod
    def get_all():
        return StudentRepository.find_all()

    @staticmethod
    def get_by_id(student_id):
        return StudentRepository.find_by_id(student_id)

    @staticmethod
    def create(data):
        student = Student(name=data['name'], email=data['email'])
        return StudentRepository.save(student)
        
        
