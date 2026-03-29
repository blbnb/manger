from sqlalchemy import create_engine, text
from config import settings
from models.user import User
from models.book import Book
from models.order import Order
from models.address import Address
from models.favorite import Favorite
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

# 连接到MySQL服务器（不指定数据库）
SERVER_URL = f"mysql+pymysql://{settings.DATABASE_USER}:{settings.DATABASE_PASSWORD}@{settings.DATABASE_HOST}:{settings.DATABASE_PORT}"
server_engine = create_engine(SERVER_URL)

# 创建数据库
print("创建数据库...")
try:
    with server_engine.connect() as conn:
        conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {settings.ADMIN_DATABASE_NAME} DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"))
        print(f"创建数据库: {settings.ADMIN_DATABASE_NAME}")
except Exception as e:
    print(f"创建管理员数据库失败: {e}")

try:
    with server_engine.connect() as conn:
        conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {settings.BUSINESS_DATABASE_NAME} DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"))
        print(f"创建数据库: {settings.BUSINESS_DATABASE_NAME}")
except Exception as e:
    print(f"创建商家数据库失败: {e}")

# 管理员数据库
ADMIN_DATABASE_URL = f"mysql+pymysql://{settings.DATABASE_USER}:{settings.DATABASE_PASSWORD}@{settings.DATABASE_HOST}:{settings.DATABASE_PORT}/{settings.ADMIN_DATABASE_NAME}"
admin_engine = create_engine(ADMIN_DATABASE_URL)

# 商家数据库
BUSINESS_DATABASE_URL = f"mysql+pymysql://{settings.DATABASE_USER}:{settings.DATABASE_PASSWORD}@{settings.DATABASE_HOST}:{settings.DATABASE_PORT}/{settings.BUSINESS_DATABASE_NAME}"
business_engine = create_engine(BUSINESS_DATABASE_URL)

# 创建表
print("\n创建表结构...")
try:
    User.__table__.create(admin_engine, checkfirst=True)
    Address.__table__.create(admin_engine, checkfirst=True)
    print("管理员数据库表创建完成")
except Exception as e:
    print(f"创建管理员数据库表失败: {e}")

try:
    User.__table__.create(business_engine, checkfirst=True)
    Book.__table__.create(business_engine, checkfirst=True)
    Order.__table__.create(business_engine, checkfirst=True)
    Address.__table__.create(business_engine, checkfirst=True)
    Favorite.__table__.create(business_engine, checkfirst=True)
    print("商家数据库表创建完成")
except Exception as e:
    print(f"创建商家数据库表失败: {e}")

# 创建默认账号
print("\n创建默认账号...")
try:
    with admin_engine.connect() as conn:
        result = conn.execute(text("SELECT user_id FROM users WHERE phone = '12345678912'")).fetchone()
        if not result:
            hashed_password = get_password_hash("123456")
            conn.execute(text("INSERT INTO users (username, phone, password, user_type, user_status, register_time) VALUES ('admin', '12345678912', :password, 'admin', 1, NOW())"), {"password": hashed_password})
            conn.commit()
            print("创建默认管理员账号: 用户名=admin, 手机号=12345678912, 密码=123456")
        else:
            print("管理员账号已存在: 12345678912")
except Exception as e:
    print(f"创建管理员账号失败: {e}")

try:
    with business_engine.connect() as conn:
        result = conn.execute(text("SELECT user_id FROM users WHERE phone = '13900139000'")).fetchone()
        if not result:
            hashed_password = get_password_hash("seller123")
            conn.execute(text("INSERT INTO users (username, phone, password, user_type, user_status, register_time) VALUES ('seller', '13900139000', :password, 'seller', 1, NOW())"), {"password": hashed_password})
            conn.commit()
            print("创建默认商家账号: 13900139000 / seller123")
        else:
            print("商家账号已存在: 13900139000")
except Exception as e:
    print(f"创建商家账号失败: {e}")

print("\n数据库初始化完成！")
print("\n默认账号信息:")
print("管理员: 用户名=admin, 手机号=12345678912, 密码=123456")
print("商家: 手机号=13900139000, 密码=seller123")
