from dataclasses import dataclass
from app import db
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

@dataclass
class Blog(db.Model):
  __tablename__ = "blogs"

  id: Mapped[int] = mapped_column(primary_key=True)
  title: Mapped[str] = mapped_column(nullable=False)
  content: Mapped[str] = mapped_column()
  user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

  def __init__(self, title, content, user_id):
    self.title = title
    self.content = content
    self.user_id = user_id
