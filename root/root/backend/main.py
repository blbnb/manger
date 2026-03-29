from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import business_engine, Base
from routers import books, users, orders, import_excel

print("开始创建数据库表结构...")
try:
    from models.user import User
    from models.book import Book
    from models.order import Order
    from models.address import Address
    
    # 业务库 bookstore_business：与商家、图书、订单一致
    User.__table__.create(bind=business_engine, checkfirst=True)
    print("用户表创建成功")
    
    Book.__table__.create(bind=business_engine, checkfirst=True)
    print("图书表创建成功")
    
    Order.__table__.create(bind=business_engine, checkfirst=True)
    print("订单表创建成功")
    
    Address.__table__.create(bind=business_engine, checkfirst=True)
    print("地址表创建成功")
    
    print("数据库连接成功")
except Exception as e:
    print(f"数据库连接失败: {e}")
    print("服务器将以无数据库模式启动")

app = FastAPI(title="Bookstore API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(books.router)
app.include_router(users.router)
app.include_router(orders.router)
app.include_router(import_excel.router)


@app.get("/")
def read_root():
    return {"message": "欢迎使用书店API", "version": "1.0.0"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
