from sqlalchemy import Column, String, Integer, Enum, DateTime, Boolean
from sqlalchemy.orm import relationship
from database import Base
import enum
from datetime import datetime


class UserType(str, enum.Enum):
    SELLER = "seller"
    ADMIN = "admin"


class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), nullable=False, unique=True)
    password = Column(String(255), nullable=False)
    phone = Column(String(11), nullable=False, unique=True)
    email = Column(String(100), nullable=True, unique=True)
    real_name = Column(String(50), nullable=True)
    avatar_url = Column(String(255), nullable=True, default="default_avatar.jpg")
    user_type = Column(String(20), nullable=False, default="seller")
    user_status = Column(Integer, nullable=False, default=1)
    register_time = Column(DateTime, nullable=False, default=datetime.utcnow)
    last_login_time = Column(DateTime, nullable=True)
    address_id = Column(Integer, nullable=True)

    books = relationship("Book", back_populates="seller")
