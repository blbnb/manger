from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from database import get_business_db
from models.book import Book
from schemas.book import BookCreate, BookUpdate, BookResponse

router = APIRouter(prefix="/api/books", tags=["books"])


@router.get("/", response_model=List[BookResponse])
def get_books(
    page: int = Query(1, ge=1),
    pageSize: int = Query(10, ge=1, le=100),
    seller_id: Optional[int] = None,
    keyword: Optional[str] = None,
    db: Session = Depends(get_business_db)
):
    query = db.query(Book)
    
    if seller_id:
        query = query.filter(Book.seller_id == seller_id)
    if keyword:
        query = query.filter(
            (Book.book_title.contains(keyword)) |
            (Book.author.contains(keyword)) |
            (Book.book_isbn.contains(keyword))
        )
    
    total = query.count()
    books = query.offset((page - 1) * pageSize).limit(pageSize).all()
    
    return books


@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_business_db)):
    book = db.query(Book).filter(Book.book_id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="图书不存在")
    
    book.view_count += 1
    db.commit()
    
    return book


@router.post("/", response_model=BookResponse)
def create_book(book: BookCreate, db: Session = Depends(get_business_db)):
    new_book = Book(**book.dict())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book


@router.put("/{book_id}", response_model=BookResponse)
def update_book(book_id: int, book_update: BookUpdate, db: Session = Depends(get_business_db)):
    book = db.query(Book).filter(Book.book_id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="图书不存在")
    
    update_data = book_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(book, field, value)
    
    db.commit()
    db.refresh(book)
    return book


@router.delete("/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_business_db)):
    book = db.query(Book).filter(Book.book_id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="图书不存在")
    
    db.delete(book)
    db.commit()
    return {"message": "删除成功"}
