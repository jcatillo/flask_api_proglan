from flask_restful import Resource
from flask import request
from services import UserService
from models import db


class UserListResource(Resource):
    def get(self):
        users = UserService.get_all()
        return [user.to_dict() for user in users], 200
    
    def get(self):
        users = UserService.get_all()
        return [user.to_dict() for user in users], 200

    def post(self):
        data = request.get_json()
        if 'username' not in data:
            return {"message": "Username is required"}, 400
        try:
            user = UserService.create(data)
            return user.to_dict(), 201
        except InterruptedError as e:
            db.session.rollback()
            return {"error": "Integrity error — possibly duplicate ID or unique field", "details": str(e)}, 400
        except Exception as e:
            db.session.rollback()
            return {"error": "Unexpected error occurred", "details": str(e)}, 500



class UserResource(Resource):
    def get(self, user_id):
        user = UserService.get_by_id(user_id)
        if not user:
            return {"message": "User not found"}, 404
        return user.to_dict(), 200
