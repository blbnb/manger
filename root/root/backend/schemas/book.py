from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class BookBase(BaseModel):
    book_title: str
    author: str
    book_isbn: Optional[str] = None
    book_cover: Optional[str] = None
    selling_price: float
    original_price: Optional[float] = None
    publisher: Optional[str] = None
    book_desc: Optional[str] = None
    book_condition: int = 3
    book_status: int = 1
    college: Optional[str] = None


class BookCreate(BookBase):
    seller_id: int
    category_id: int = 1
    book_stock: int = 1


class BookUpdate(BaseModel):
    book_title: Optional[str] = None
    author: Optional[str] = None
    book_isbn: Optional[str] = None
    book_cover: Optional[str] = None
    selling_price: Optional[float] = None
    original_price: Optional[float] = None
    publisher: Optional[str] = None
    book_desc: Optional[str] = None
    book_condition: Optional[int] = None
    book_status: Optional[int] = None
    book_stock: Optional[int] = None
    college: Optional[str] = None
    category_id: Optional[int] = None


class BookResponse(BookBase):
    book_id: int
    seller_id: int
    category_id: int
    book_stock: int
    view_count: int
    create_time: Optional[datetime] = None
    update_time: Optional[datetime] = None

    class Config:
        from_attributes = True
