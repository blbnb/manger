from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List
from database import get_business_db
from models.book import Book
from schemas.book import BookResponse
import openpyxl
import tempfile
import os

router = APIRouter(prefix="/api/import", tags=["import"])


@router.post("/excel")
async def import_excel(
    file: UploadFile = File(...),
    seller_id: int = Form(...),
    db: Session = Depends(get_business_db)
):
    if not file.filename.endswith(('.xlsx', '.xls')):
        raise HTTPException(status_code=400, detail="只支持Excel文件格式(.xlsx, .xls)")
    
    temp_file = None
    try:
        contents = await file.read()
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.xlsx')
        temp_file.write(contents)
        temp_file.close()
        
        wb = openpyxl.load_workbook(temp_file.name)
        sheet = wb.active
        
        headers = []
        for cell in sheet[2]:
            if cell.value:
                headers.append((cell.column - 1, str(cell.value).strip()))
        
        col_mapping = {
            '教材名称': 'title',
            '作者': 'author',
            '出版社': 'publisher',
            '参考定价': 'price',
            '教材编码': 'isbn',
            '备注': 'description',
            '课程名称': 'course'
        }
        
        col_indices = {}
        for idx, header in headers:
            if header in col_mapping:
                col_indices[col_mapping[header]] = idx
        
        required_cols = ['title', 'author', 'price']
        for col in required_cols:
            if col not in col_indices:
                raise HTTPException(status_code=400, detail=f"Excel文件缺少必需列: {col}")
        
        imported_count = 0
        skipped_count = 0
        errors = []
        
        for row_idx, row in enumerate(sheet.iter_rows(min_row=3, values_only=True), start=3):
            try:
                title = row[col_indices['title']]
                author = row[col_indices['author']]
                price = row[col_indices['price']]
                
                if not title or not author or not price:
                    skipped_count += 1
                    continue
                
                try:
                    price_val = float(price)
                except (ValueError, TypeError):
                    skipped_count += 1
                    continue
                
                isbn = str(row[col_indices['isbn']])[:13] if 'isbn' in col_indices and row[col_indices['isbn']] else None
                publisher = str(row[col_indices['publisher']]).replace('\n', ' ') if 'publisher' in col_indices and row[col_indices['publisher']] else None
                description = str(row[col_indices['description']]) if 'description' in col_indices and row[col_indices['description']] else None
                course = str(row[col_indices['course']]) if 'course' in col_indices and row[col_indices['course']] else None
                
                desc_text = description or ""
                if course:
                    desc_text = f"课程: {course}\n{desc_text}"
                
                new_book = Book(
                    seller_id=seller_id,
                    category_id=1,
                    book_title=str(title).strip(),
                    book_isbn=isbn,
                    author=str(author).strip(),
                    publisher=publisher,
                    book_condition=1,
                    original_price=price_val,
                    selling_price=price_val,
                    book_stock=1,
                    book_desc=desc_text.strip() if desc_text.strip() else None,
                    book_status=1,
                    view_count=0
                )
                
                db.add(new_book)
                imported_count += 1
                
            except Exception as e:
                errors.append(f"第{row_idx}行: {str(e)}")
                skipped_count += 1
                continue
        
        db.commit()
        
        return {
            "success": True,
            "message": f"成功导入 {imported_count} 本书籍",
            "imported_count": imported_count,
            "skipped_count": skipped_count,
            "errors": errors[:10]
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"导入失败: {str(e)}")
    finally:
        if temp_file and os.path.exists(temp_file.name):
            os.unlink(temp_file.name)
