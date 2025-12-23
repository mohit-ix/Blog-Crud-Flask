from flask import request
from marshmallow import ValidationError

def validate(schema):
  def decorator(fn):
    def wrapper(*args, **kwargs):
      try:
        data = schema().load(request.get_json())
        request.validated_data = data
      except ValidationError as err:
        return { "schema incorrect": err.messages }, 400
      
      return fn(*args, **kwargs)
    return wrapper
  return decorator
