from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from config import settings

# 管理员数据库连接
ADMIN_DATABASE_URL = f"mysql+pymysql://{settings.DATABASE_USER}:{settings.DATABASE_PASSWORD}@{settings.DATABASE_HOST}:{settings.DATABASE_PORT}/{settings.ADMIN_DATABASE_NAME}"
admin_engine = create_engine(
    ADMIN_DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=3600,
    pool_size=5,
    max_overflow=10,
    pool_timeout=30,
    connect_args={"connect_timeout": 10}
)
AdminSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=admin_engine)

# 商家数据库连接（图书、订单、商家用户等业务数据）
BUSINESS_DATABASE_URL = f"mysql+pymysql://{settings.DATABASE_USER}:{settings.DATABASE_PASSWORD}@{settings.DATABASE_HOST}:{settings.DATABASE_PORT}/{settings.BUSINESS_DATABASE_NAME}"
business_engine = create_engine(
    BUSINESS_DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=3600,
    pool_size=5,
    max_overflow=10,
    pool_timeout=30,
    connect_args={"connect_timeout": 10}
)
BusinessSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=business_engine)

# 默认数据库连接（用于向后兼容）
DATABASE_URL = f"mysql+pymysql://{settings.DATABASE_USER}:{settings.DATABASE_PASSWORD}@{settings.DATABASE_HOST}:{settings.DATABASE_PORT}/{settings.DATABASE_NAME}"
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=3600,
    pool_size=5,
    max_overflow=10,
    pool_timeout=30,
    connect_args={"connect_timeout": 10}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_admin_db():
    """获取管理员数据库会话"""
    db = AdminSessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_business_db():
    """获取商家数据库会话"""
    db = BusinessSessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_db():
    """获取默认数据库会话（用于向后兼容）"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
