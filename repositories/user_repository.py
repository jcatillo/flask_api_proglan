from models import User
from models import db

class UserRepository:
    @staticmethod
    def find_all():
        return User.query.all()
    
    @staticmethod
    def find_by_id(user_id):
        return User.query.get(user_id)
    
    @staticmethod
    def save(user):
        db.session.add(user)
        db.session.commit()
        return user
        
