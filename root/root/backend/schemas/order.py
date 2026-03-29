from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from models.order import OrderStatus


class OrderBase(BaseModel):
    buyerId: str
    sellerId: str
    bookId: str
    price: float
    status: str = OrderStatus.PENDING
    shippingAddress: Optional[dict] = None
    contactPhone: Optional[str] = None
    paymentMethod: Optional[str] = None


class OrderCreate(OrderBase):
    orderNo: str


class OrderUpdate(BaseModel):
    status: Optional[str] = None
    shippingAddress: Optional[dict] = None
    contactPhone: Optional[str] = None
    paymentMethod: Optional[str] = None
    paymentTime: Optional[datetime] = None
    shippingTime: Optional[datetime] = None
    completionTime: Optional[datetime] = None


class OrderResponse(OrderBase):
    id: str
    orderNo: str
    paymentTime: Optional[datetime] = None
    shippingTime: Optional[datetime] = None
    completionTime: Optional[datetime] = None
    createdAt: Optional[datetime] = None
    updatedAt: Optional[datetime] = None

    class Config:
        from_attributes = True
