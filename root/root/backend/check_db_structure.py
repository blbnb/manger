from sqlalchemy import create_engine, text
from config import settings

# 连接到管理员数据库
ADMIN_DATABASE_URL = f"mysql+pymysql://{settings.DATABASE_USER}:{settings.DATABASE_PASSWORD}@{settings.DATABASE_HOST}:{settings.DATABASE_PORT}/{settings.ADMIN_DATABASE_NAME}"
admin_engine = create_engine(ADMIN_DATABASE_URL)

print("检查数据库表结构...")
try:
    with admin_engine.connect() as conn:
        # 查询 users 表结构
        result = conn.execute(text("DESCRIBE users")).fetchall()
        print("users 表结构:")
        for row in result:
            print(f"字段: {row[0]}, 类型: {row[1]}, 是否为空: {row[2]}, 键: {row[3]}, 默认值: {row[4]}, 额外: {row[5]}")
        
        # 再次查询管理员账号
        result_users = conn.execute(text("SELECT user_id, username, phone, LENGTH(phone) as phone_length FROM users WHERE user_type = 'admin'")).fetchall()
        print("\n管理员账号详细信息:")
        for row in result_users:
            print(f"ID: {row[0]}, 用户名: {row[1]}, 手机号: '{row[2]}', 手机号长度: {row[3]}")
        
        # 测试使用手机号查询
        test_phone = settings.ROOT_ADMIN_PHONE
        result_test = conn.execute(text("SELECT user_id FROM users WHERE phone = :phone AND user_type = 'admin'"), {"phone": test_phone}).fetchone()
        print(f"\n使用手机号 '{test_phone}' 查询结果: {result_test}")
        
        # 测试使用 LIKE 查询
        result_like = conn.execute(text("SELECT user_id, phone FROM users WHERE phone LIKE :phone AND user_type = 'admin'"), {"phone": f"%{test_phone}%"}).fetchall()
        print(f"使用 LIKE '%{test_phone}%' 查询结果: {result_like}")
except Exception as e:
    print(f"检查失败: {e}")

print("检查完成！")