from flask import request
from app import db, jwt
from flask_jwt_extended import jwt_required, current_user
from src.model.user import User
from src.model.blog import Blog
from sqlalchemy import select

@jwt.user_lookup_loader
def load_user(jwt_header, jwt_payload):
  user_id = jwt_payload["sub"]
  user = User.query.get(user_id)

  if not user:
    return { "message": "user does not exist" }, 401
  
  return { "id": user.id, "email": user.email }

class BlogController:

  @staticmethod
  @jwt_required()
  def getBlogs():
    user_id = current_user["id"]
    print(user_id)

    blogs = db.session.execute(Blog.query.filter_by(user_id=user_id)).scalars()
    print(blogs)

    blogs_list = [
        {
            "id": b.id,
            "title": b.title,
            "content": b.content,
            "user_id": b.user_id,
        }
        for b in blogs
    ]

    print('blog', blogs_list)

    return { "message": "blogs retrieved", "blogs": blogs_list }, 200
  
  @staticmethod
  @jwt_required()
  def createBlog():
    data = request.get_json()
    user_id = current_user["id"]

    title = data["title"]
    content = data["content"]

    blog = Blog(title, content, user_id)

    db.session.add(blog)
    db.session.commit()

    blog_json = {
      "id": blog.id,
      "title": blog.title,
      "content": blog.content,
      "user_id": blog.user_id
    }

    return { "message": "new blog created", "blog": blog_json }, 201
  
  @jwt_required()
  def deleteBlog(id):
    user_id = current_user["id"]

    result = Blog.query.filter_by(id=id, user_id=user_id).delete(synchronize_session=False)
    db.session.commit()

    print(result)

    return { "message": "blog deleted", "data": None }, 200
  
  @jwt_required()
  def updateBlog(id):
    data = request.get_json()
    user_id = current_user["id"]

    blog = Blog.query.filter_by(id=id, user_id=user_id).first()

    if not blog:
      return { "message": "blog does not exist", "data": None }, 404

    if "title" in data:
      blog.title = data["title"]

    if "content" in data:
      blog.content = data["content"]

    db.session.commit()

    blog_json = {
      "id": blog.id,
      "title": blog.title,
      "content": blog.content,
      "user_id": blog.user_id
    }

    return { "message": "blog updated successfully", "data": blog_json }, 200
  
  @jwt_required()
  def loadAllBlogs():
    blogs = db.session.execute(select(Blog.id, Blog.title, Blog.content, User.id, User.email).join(User, Blog.user_id == User.id))

    blogs_list = [
        {
            "id": b.id,
            "title": b.title,
            "content": b.content,
            "user_id": b.id,
            "email": b.email,
        }
        for b in blogs
    ]

    return { "message": "blogs found", "data": blogs_list }, 200