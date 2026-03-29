from sqlalchemy import create_engine, text
from config import settings

# 连接到管理员数据库
ADMIN_DATABASE_URL = f"mysql+pymysql://{settings.DATABASE_USER}:{settings.DATABASE_PASSWORD}@{settings.DATABASE_HOST}:{settings.DATABASE_PORT}/{settings.ADMIN_DATABASE_NAME}"
admin_engine = create_engine(ADMIN_DATABASE_URL)

print("更新管理员手机号...")
try:
    with admin_engine.connect() as conn:
        # 检查是否存在旧手机号的管理员账号
        result = conn.execute(text("SELECT user_id FROM users WHERE phone = '12345678912' AND user_type = 'admin'")).fetchone()
        if result:
            # 更新手机号
            conn.execute(text("UPDATE users SET phone = '123456789' WHERE phone = '12345678912' AND user_type = 'admin'"))
            conn.commit()
            print("管理员手机号已更新为: 123456789")
        else:
            # 检查是否已存在新手机号的管理员账号
            result_new = conn.execute(text("SELECT user_id FROM users WHERE phone = '123456789' AND user_type = 'admin'")).fetchone()
            if result_new:
                print("管理员账号已存在: 123456789")
            else:
                # 创建新的管理员账号
                from passlib.context import CryptContext
                pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
                hashed_password = pwd_context.hash("123456")
                conn.execute(text("INSERT INTO users (username, phone, password, user_type, user_status, register_time) VALUES ('admin', '123456789', :password, 'admin', 1, NOW())"), {"password": hashed_password})
                conn.commit()
                print("创建新管理员账号: 手机号=123456789, 密码=123456")
except Exception as e:
    print(f"更新管理员手机号失败: {e}")

print("操作完成！")