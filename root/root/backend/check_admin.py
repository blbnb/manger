from sqlalchemy import create_engine, text
from config import settings

# 连接到管理员数据库
ADMIN_DATABASE_URL = f"mysql+pymysql://{settings.DATABASE_USER}:{settings.DATABASE_PASSWORD}@{settings.DATABASE_HOST}:{settings.DATABASE_PORT}/{settings.ADMIN_DATABASE_NAME}"
admin_engine = create_engine(ADMIN_DATABASE_URL)

print("检查管理员账号信息...")
try:
    with admin_engine.connect() as conn:
        # 查询所有管理员账号
        result = conn.execute(text("SELECT user_id, username, phone, user_type FROM users WHERE user_type = 'admin'")).fetchall()
        
        if result:
            print(f"找到 {len(result)} 个管理员账号:")
            for row in result:
                print(f"ID: {row[0]}, 用户名: {row[1]}, 手机号: {row[2]}, 类型: {row[3]}")
        else:
            print("未找到管理员账号")
            
        # 检查配置中的手机号
        print(f"\n配置中的管理员手机号: {settings.ROOT_ADMIN_PHONE}")
        print(f"配置中的管理员密码: {settings.ROOT_ADMIN_PASSWORD}")
        
        # 检查是否存在配置中的手机号
        result_config = conn.execute(text("SELECT user_id FROM users WHERE phone = :phone AND user_type = 'admin'"), {"phone": settings.ROOT_ADMIN_PHONE}).fetchone()
        if result_config:
            print(f"配置中的手机号 {settings.ROOT_ADMIN_PHONE} 已存在于数据库中")
        else:
            print(f"配置中的手机号 {settings.ROOT_ADMIN_PHONE} 不存在于数据库中")
            
            # 检查是否存在旧手机号
            result_old = conn.execute(text("SELECT user_id FROM users WHERE phone = '12345678912' AND user_type = 'admin'")).fetchone()
            if result_old:
                print("旧手机号 12345678912 仍然存在")
except Exception as e:
    print(f"检查失败: {e}")

print("检查完成！")