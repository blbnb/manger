from sqlalchemy import Column, String, ForeignKey, Integer
from sqlalchemy.orm import relationship
from database import Base


class Favorite(Base):
    __tablename__ = "favorites"

    id = Column(String(36), primary_key=True)
    userId = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    bookId = Column(Integer, ForeignKey("books.book_id"), nullable=False)

    # 移除关联关系，避免级联删除时的错误
    # user = relationship("User", back_populates="favorites")
    # book = relationship("Book", back_populates="favorites")
