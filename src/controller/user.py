from flask import request, g
from src.model.user import User
from src.middleware.validator import validate
from src.validators.userValidator import UserSchema
from app import db
from flask_jwt_extended import create_access_token
import datetime

class UserController:
  @staticmethod
  # @validate(UserSchema)
  def signInCont():
    data = request.get_json()

    email = data["email"]
    password  = data["password"]

    if User.query.filter_by(email=email).first():
      return { "message": "user already exists", "data": None }, 409
    
    user = User(email)
    user.set_password(password)

    db.session.add(user)
    db.session.commit()

    return { "message": "new user created", "data": None }, 201
  
  @staticmethod
  @validate(UserSchema)
  def loginCont():
    data = request.get_json()

    email = data['email']
    password = data['password']

    user = User.query.filter_by(email=email).first()

    if not user:
      return { "message": "user not found", "data": None }, 404
    
    compare = user.compare_password(password)
    if not compare:
      return { "message": "password incorrect", "data": None }, 401
    
    access_token = create_access_token(identity=str(user.id), expires_delta=datetime.timedelta(hours=2))
    
    return { "message": "user logged in", "data": { "access_token": access_token } }, 200