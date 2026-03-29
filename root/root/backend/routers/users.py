from fastapi import APIRouter, Depends, HTTPException, status, Header
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import List, Optional
from database import get_db, get_admin_db, get_business_db
from models.user import User
from schemas.user import UserCreate, UserUpdate, UserResponse, LoginRequest, Token, AdminLoginRequest, ChangePasswordRequest
from passlib.context import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta
from config import settings

router = APIRouter(prefix="/api/users", tags=["users"])
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt


def get_current_admin(
    db: Session = Depends(get_admin_db),
    authorization: Optional[str] = Header(None),
) -> User:
    """校验 Root 管理员 JWT（仅 admin 库中 user_type=admin）。"""
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="未登录或令牌无效",
            headers={"WWW-Authenticate": "Bearer"},
        )
    token = authorization[7:].strip()
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id = int(payload.get("sub"))
    except (JWTError, TypeError, ValueError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="无效令牌",
            headers={"WWW-Authenticate": "Bearer"},
        )
    user = db.query(User).filter(User.user_id == user_id).first()
    if not user or user.user_type != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="需要 Root 管理员权限")
    return user


@router.post("/register")
def register_disabled():
    """已关闭公开注册：C 端用户请使用其它流程；商家由 Root 在后台创建。"""
    raise HTTPException(status_code=403, detail="已关闭公开注册")


@router.post("/admin/register")
def admin_register_disabled():
    """已关闭 Root 自助注册，仅使用配置中的唯一管理员账号登录。"""
    raise HTTPException(status_code=403, detail="已关闭 Root 自助注册，请使用系统预置的唯一管理员账号登录")


@router.post("/seller/register")
def seller_register_disabled():
    """商家账号仅可由 Root 在「商家管理」中创建。"""
    raise HTTPException(status_code=403, detail="商家账号仅可由 Root 管理员在后台创建")


@router.post("/login", response_model=Token)
def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.phone == login_data.phone).first()
    if not user or not verify_password(login_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="手机号或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 如果指定了user_type，验证用户类型是否匹配
    if login_data.user_type and user.user_type != login_data.user_type:
        if login_data.user_type == "admin":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="该账号不是管理员账号"
            )
        elif login_data.user_type == "seller":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="该账号不是商家账号"
            )
    
    # 更新最后登录时间
    user.last_login_time = datetime.utcnow()
    db.commit()
    
    access_token = create_access_token(data={"sub": str(user.user_id), "user_type": user.user_type})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_id": user.user_id,
        "user_type": user.user_type
    }


@router.post("/admin/login", response_model=Token)
def admin_login(login_data: AdminLoginRequest, db: Session = Depends(get_admin_db)):
    """Root 登录：支持用户名或手机号登录"""
    username = login_data.username
    phone = login_data.phone
    
    if not username and not phone:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="请提供用户名或手机号",
        )
    
    # 验证用户名（如果提供了）
    if username is not None and username != settings.ROOT_ADMIN_USERNAME:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 验证手机号（如果提供了）
    if phone is not None and phone != settings.ROOT_ADMIN_PHONE:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="手机号或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 如果提供了用户名，必须匹配；如果提供了手机号，必须匹配
    # 至少提供一个且匹配
    username_valid = username is not None and username == settings.ROOT_ADMIN_USERNAME
    phone_valid = phone is not None and phone == settings.ROOT_ADMIN_PHONE
    
    if not username_valid and not phone_valid:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或手机号错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    if login_data.password != settings.ROOT_ADMIN_PASSWORD:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user = db.query(User).filter(
        User.phone == settings.ROOT_ADMIN_PHONE,
        User.user_type == "admin",
    ).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="管理员账号未初始化，请先运行 backend/init_databases.py",
        )

    user.last_login_time = datetime.utcnow()
    db.commit()

    access_token = create_access_token(data={"sub": str(user.user_id), "user_type": user.user_type})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_id": user.user_id,
        "user_type": user.user_type
    }


@router.post("/admin/change-password")
def admin_change_password(
    password_data: ChangePasswordRequest,
    db: Session = Depends(get_admin_db),
    _: User = Depends(get_current_admin),
):
    """Root 修改密码"""
    user = db.query(User).filter(
        User.phone == settings.ROOT_ADMIN_PHONE,
        User.user_type == "admin",
    ).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="管理员账号不存在",
        )
    
    if password_data.old_password != settings.ROOT_ADMIN_PASSWORD:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="原密码错误",
        )
    
    if password_data.new_password == settings.ROOT_ADMIN_PASSWORD:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="新密码不能与原密码相同",
        )
    
    settings.ROOT_ADMIN_PASSWORD = password_data.new_password
    
    return {"message": "密码修改成功"}


@router.post("/seller/login", response_model=Token)
def seller_login(login_data: LoginRequest, db: Session = Depends(get_business_db)):
    """商家登录接口 - 使用business数据库"""
    user = db.query(User).filter(User.phone == login_data.phone).first()
    if not user or not verify_password(login_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="手机号或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 验证必须是商家
    if user.user_type != "seller":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="该账号不是商家账号"
        )
    
    # 更新最后登录时间
    user.last_login_time = datetime.utcnow()
    db.commit()
    
    access_token = create_access_token(data={"sub": str(user.user_id), "user_type": user.user_type})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_id": user.user_id,
        "user_type": user.user_type
    }


@router.get("/", response_model=List[UserResponse])
def get_users(
    user_type: Optional[str] = None,
    page: int = 1,
    pageSize: int = 10,
    db: Session = Depends(get_db)
):
    query = db.query(User)
    if user_type:
        query = query.filter(User.user_type == user_type)
    users = query.offset((page - 1) * pageSize).limit(pageSize).all()
    return users


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.user_id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    return user


@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user_update: UserUpdate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.user_id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    update_data = user_update.dict(exclude_unset=True)
    if "password" in update_data:
        update_data["password"] = get_password_hash(update_data["password"])
    
    for field, value in update_data.items():
        setattr(user, field, value)
    
    db.commit()
    db.refresh(user)
    return user


@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.user_id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    # 手动删除与用户相关的记录
    # 使用 try-except 块来捕获表不存在的错误
    try:
        # 删除用户的收藏记录
        db.execute(text("DELETE FROM favorites WHERE userId = :user_id"), {"user_id": user_id})
    except Exception:
        pass
    
    try:
        # 删除用户作为买家的订单
        db.execute(text("DELETE FROM orders WHERE buyerId = :user_id"), {"user_id": user_id})
    except Exception:
        pass
    
    try:
        # 删除用户作为卖家的订单
        db.execute(text("DELETE FROM orders WHERE sellerId = :user_id"), {"user_id": user_id})
    except Exception:
        pass
    
    try:
        # 删除用户的书籍
        db.execute(text("DELETE FROM books WHERE sellerId = :user_id"), {"user_id": user_id})
    except Exception:
        pass
    
    try:
        # 删除用户的地址
        db.execute(text("DELETE FROM addresses WHERE user_id = :user_id"), {"user_id": user_id})
    except Exception:
        pass
    
    # 删除用户
    db.delete(user)
    db.commit()
    return {"message": "删除成功"}


# ==================== 商家账号管理接口（Root系统管理Business系统账号） ====================

@router.get("/business/sellers", response_model=List[UserResponse])
def get_business_sellers(
    page: int = 1,
    pageSize: int = 10,
    db: Session = Depends(get_business_db),
    _: User = Depends(get_current_admin),
):
    """获取所有商家账号列表 - 从business数据库（需 Root 登录）"""
    query = db.query(User).filter(User.user_type == "seller")
    users = query.offset((page - 1) * pageSize).limit(pageSize).all()
    return users


@router.get("/business/sellers/{user_id}", response_model=UserResponse)
def get_business_seller(
    user_id: int,
    db: Session = Depends(get_business_db),
    _: User = Depends(get_current_admin),
):
    """获取单个商家账号信息 - 从business数据库（需 Root 登录）"""
    user = db.query(User).filter(User.user_id == user_id, User.user_type == "seller").first()
    if not user:
        raise HTTPException(status_code=404, detail="商家不存在")
    return user


@router.post("/business/sellers", response_model=UserResponse)
def create_business_seller(
    user: UserCreate,
    db: Session = Depends(get_business_db),
    _: User = Depends(get_current_admin),
):
    """创建商家账号 - 在business数据库（需 Root 登录）"""
    existing_user = db.query(User).filter(User.phone == user.phone).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="手机号已注册")
    
    existing_username = db.query(User).filter(User.username == user.username).first()
    if existing_username:
        raise HTTPException(status_code=400, detail="用户名已存在")
    
    hashed_password = get_password_hash(user.password)
    new_user = User(
        username=user.username,
        phone=user.phone,
        email=user.email,
        real_name=user.real_name,
        avatar_url=user.avatar_url,
        user_type="seller",
        password=hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.put("/business/sellers/{user_id}", response_model=UserResponse)
def update_business_seller(
    user_id: int,
    user_update: UserUpdate,
    db: Session = Depends(get_business_db),
    _: User = Depends(get_current_admin),
):
    """更新商家账号信息 - 在business数据库（需 Root 登录）"""
    user = db.query(User).filter(User.user_id == user_id, User.user_type == "seller").first()
    if not user:
        raise HTTPException(status_code=404, detail="商家不存在")
    
    update_data = user_update.dict(exclude_unset=True)
    if "password" in update_data and update_data["password"]:
        update_data["password"] = get_password_hash(update_data["password"])
    
    for field, value in update_data.items():
        setattr(user, field, value)
    
    db.commit()
    db.refresh(user)
    return user


@router.delete("/business/sellers/{user_id}")
def delete_business_seller(
    user_id: int,
    db: Session = Depends(get_business_db),
    _: User = Depends(get_current_admin),
):
    """删除商家账号 - 从business数据库（需 Root 登录）"""
    user = db.query(User).filter(User.user_id == user_id, User.user_type == "seller").first()
    if not user:
        raise HTTPException(status_code=404, detail="商家不存在")
    
    # 删除与用户相关的记录
    try:
        db.execute(text("DELETE FROM favorites WHERE userId = :user_id"), {"user_id": user_id})
    except Exception:
        pass
    
    try:
        db.execute(text("DELETE FROM orders WHERE buyerId = :user_id"), {"user_id": user_id})
    except Exception:
        pass
    
    try:
        db.execute(text("DELETE FROM orders WHERE sellerId = :user_id"), {"user_id": user_id})
    except Exception:
        pass
    
    try:
        db.execute(text("DELETE FROM books WHERE sellerId = :user_id"), {"user_id": user_id})
    except Exception:
        pass
    
    try:
        db.execute(text("DELETE FROM addresses WHERE user_id = :user_id"), {"user_id": user_id})
    except Exception:
        pass
    
    db.delete(user)
    db.commit()
    return {"message": "商家账号删除成功"}


@router.get("/business/stats")
def get_business_stats(
    db: Session = Depends(get_business_db),
    _: User = Depends(get_current_admin),
):
    """获取 Business 系统统计信息（需 Root 登录）"""
    total_sellers = db.query(User).filter(User.user_type == "seller").count()
    total_books = db.execute(text("SELECT COUNT(*) FROM books")).scalar() or 0
    total_orders = db.execute(text("SELECT COUNT(*) FROM orders")).scalar() or 0
    
    return {
        "total_sellers": total_sellers,
        "total_books": total_books,
        "total_orders": total_orders
    }
