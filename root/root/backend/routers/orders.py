from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from database import get_business_db
from models.order import Order
from schemas.order import OrderCreate, OrderUpdate, OrderResponse
import uuid

router = APIRouter(prefix="/api/orders", tags=["orders"])


@router.get("/", response_model=List[OrderResponse])
def get_orders(
    page: int = Query(1, ge=1),
    pageSize: int = Query(10, ge=1, le=100),
    buyerId: Optional[str] = None,
    sellerId: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_business_db)
):
    query = db.query(Order)
    
    if buyerId:
        query = query.filter(Order.buyerId == buyerId)
    if sellerId:
        query = query.filter(Order.sellerId == sellerId)
    if status:
        query = query.filter(Order.status == status)
    
    orders = query.offset((page - 1) * pageSize).limit(pageSize).all()
    return orders


@router.get("/{order_id}", response_model=OrderResponse)
def get_order(order_id: str, db: Session = Depends(get_business_db)):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="订单不存在")
    return order


@router.post("/", response_model=OrderResponse)
def create_order(order: OrderCreate, db: Session = Depends(get_business_db)):
    new_order = Order(
        id=str(uuid.uuid4()),
        **order.dict()
    )
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order


@router.put("/{order_id}", response_model=OrderResponse)
def update_order(order_id: str, order_update: OrderUpdate, db: Session = Depends(get_business_db)):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="订单不存在")
    
    update_data = order_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(order, field, value)
    
    db.commit()
    db.refresh(order)
    return order


@router.delete("/{order_id}")
def delete_order(order_id: str, db: Session = Depends(get_business_db)):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="订单不存在")
    
    db.delete(order)
    db.commit()
    return {"message": "删除成功"}
