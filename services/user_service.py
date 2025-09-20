from repositories import UserRepository
from models import User

class UserService:
    @staticmethod
    def get_all():
        return UserRepository.find_all()

    @staticmethod
    def get_by_id(user_id):
        return UserRepository.find_by_id(user_id)

    @staticmethod
    def create(data):
        user = User(username=data['username'])
        result = UserRepository.save(user)

        # If an error tuple is returned (dict + status code), propagate it
        if isinstance(result, tuple):
            return result

        return result  # the actual User object

