from flask import Blueprint
from src.controller.user import UserController

user_bp = Blueprint("auth", __name__, url_prefix="/auth")

user_bp.route("/signin", methods=["POST"])(UserController.signInCont)
user_bp.post("/login")(UserController.loginCont)