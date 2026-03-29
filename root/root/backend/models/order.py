from sqlalchemy import Column, String, DECIMAL, Enum, ForeignKey, DateTime, JSON, Integer
from sqlalchemy.orm import relationship
from database import Base
import enum
from datetime import datetime


class OrderStatus(str, enum.Enum):
    PENDING = "pending"
    PAID = "paid"
    SHIPPED = "shipped"
    RECEIVED = "received"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class Order(Base):
    __tablename__ = "orders"

    id = Column(String(36), primary_key=True)
    orderNo = Column(String(50), unique=True, nullable=False)
    buyerId = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    sellerId = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    bookId = Column(Integer, ForeignKey("books.book_id"), nullable=False)
    price = Column(DECIMAL(10, 2), nullable=False)
    status = Column(String(20), default=OrderStatus.PENDING)
    shippingAddress = Column(JSON, nullable=True)
    contactPhone = Column(String(20), nullable=True)
    paymentMethod = Column(String(50), nullable=True)
    paymentTime = Column(DateTime, nullable=True)
    shippingTime = Column(DateTime, nullable=True)
    completionTime = Column(DateTime, nullable=True)

    # 移除关联关系，避免级联删除时的错误
    # buyer = relationship("User", foreign_keys=[buyerId], back_populates="buyerOrders")
    # seller = relationship("User", foreign_keys=[sellerId], back_populates="sellerOrders")
    # book = relationship("Book", back_populates="orders")
