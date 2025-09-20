from flask import Flask
from flask_restful import Api
from models import db
from controllers import UserListResource, UserResource
from controllers import StudentListResource, StudentResource

app = Flask(__name__)
api = Api(app)

# DB Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.before_request
def create_tables():
    db.create_all()

# User routes
api.add_resource(UserListResource, '/api/users')
api.add_resource(UserResource, '/api/users/<int:user_id>')

# Student routes
api.add_resource(StudentListResource, '/api/students')
api.add_resource(StudentResource, '/api/students/<int:student_id>')

if __name__ == '__main__':
    app.run(debug=True)
