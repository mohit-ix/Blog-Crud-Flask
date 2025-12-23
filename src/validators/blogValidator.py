from marshmallow import Schema, fields

class BlogSchema(Schema):
  title = fields.String(required=True)
  content = fields.String(required=True)