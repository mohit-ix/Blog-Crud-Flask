from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List
from app import db

class User(db.Model):
  __tablename__ = "users"

  id: Mapped[int] = mapped_column(primary_key=True)
  email: Mapped[str] = mapped_column(unique=True, nullable=False)
  password: Mapped[str] = mapped_column(nullable=False)

  blogs: Mapped[List["Blog"]] = relationship()

  def __init__(self, email):
    self.email = email

  def set_password(self, password):
    self.password = generate_password_hash(password)

  def compare_password(self, password):
    return check_password_hash(self.password, password)