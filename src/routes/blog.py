from flask import Blueprint
from src.controller.blog import BlogController

blog_bp = Blueprint('blog', __name__, url_prefix="/blog")

blog_bp.get("/")(BlogController.getBlogs)
blog_bp.post("/create")(BlogController.createBlog)
blog_bp.put("/<int:id>")(BlogController.updateBlog)
blog_bp.delete("/<int:id>")(BlogController.deleteBlog)
blog_bp.get("/all")(BlogController.loadAllBlogs)