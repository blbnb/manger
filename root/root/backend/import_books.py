import json
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.orm import Session
from database import engine, SessionLocal, Base
from models.book import Book
from models.user import User
from models.order import Order
from models.favorite import Favorite
from models.address import Address

Base.metadata.create_all(bind=engine)


def import_books_from_json():
    db = SessionLocal()
    try:
        json_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "books_data.json")
        
        with open(json_path, 'r', encoding='utf-8') as f:
            books_data = json.load(f)
        
        print(f"读取到 {len(books_data)} 本图书数据")
        
        imported_count = 0
        for book_data in books_data:
            try:
                existing_book = db.query(Book).filter(Book.id == book_data.get('id')).first()
                if existing_book:
                    print(f"图书已存在，跳过: {book_data.get('title')}")
                    continue
                
                book = Book(
                    id=book_data.get('id', ''),
                    title=book_data.get('title', ''),
                    author=book_data.get('author', ''),
                    ISBN=book_data.get('ISBN', ''),
                    image=book_data.get('image', ''),
                    price=float(book_data.get('price', 0)),
                    originalPrice=float(book_data.get('originalPrice', 0)) if book_data.get('originalPrice') else None,
                    category=book_data.get('category', ''),
                    college=book_data.get('college', ''),
                    description=book_data.get('description', ''),
                    condition=book_data.get('condition', '八成新'),
                    status=book_data.get('status', '在售'),
                    viewCount=book_data.get('viewCount', 0),
                    favoriteCount=book_data.get('favoriteCount', 0),
                    sellerId=book_data.get('sellerId', '')
                )
                db.add(book)
                imported_count += 1
                print(f"导入图书: {book_data.get('title')}")
            except Exception as e:
                print(f"导入图书失败 {book_data.get('title')}: {e}")
                continue
        
        db.commit()
        print(f"\n成功导入 {imported_count} 本图书")
        
    except Exception as e:
        print(f"导入失败: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    import_books_from_json()
