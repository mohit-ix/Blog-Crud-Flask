from flask import Blueprint

error_bp = Blueprint("errors", __name__)

@error_bp.app_errorhandler(404)
def not_found(err):
  print(err)
  return { "error": "endpoint not found" }, 404

@error_bp.app_errorhandler(Exception)
def unexpected_err(err):
  print(err)
  return { "error": "caught an unexpected error" }, 500