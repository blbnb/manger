from sqlalchemy import Column, String, Integer, Text, DECIMAL, Enum, ForeignKey, DateTime, Date
from sqlalchemy.orm import relationship
from database import Base
import enum
from datetime import datetime


class BookStatus(str, enum.Enum):
    AVAILABLE = "在售"
    SOLD = "已售出"
    OFFLINE = "下架"


class BookCondition(str, enum.Enum):
    NEW = "全新"
    ALMOST_NEW = "九成新"
    GOOD = "八成新"
    FAIR = "七成新"


class Book(Base):
    __tablename__ = "books"

    book_id = Column(Integer, primary_key=True, autoincrement=True)
    seller_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    category_id = Column(Integer, nullable=False, default=1)
    book_title = Column(String(255), nullable=False)
    book_isbn = Column(String(13), nullable=True)
    author = Column(String(100), nullable=False)
    publisher = Column(String(100), nullable=True)
    publish_date = Column(Date, nullable=True)
    book_cover = Column(String(255), nullable=True, default="default_cover.jpg")
    book_condition = Column(Integer, nullable=False, default=1)
    original_price = Column(DECIMAL(10, 2), nullable=True)
    selling_price = Column(DECIMAL(10, 2), nullable=False)
    book_stock = Column(Integer, nullable=False, default=1)
    book_desc = Column(Text, nullable=True)
    book_status = Column(Integer, nullable=False, default=1)
    view_count = Column(Integer, nullable=False, default=0)
    college = Column(String(50), nullable=True)
    create_time = Column(DateTime, nullable=False, default=datetime.utcnow)
    update_time = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    seller = relationship("User", back_populates="books")
