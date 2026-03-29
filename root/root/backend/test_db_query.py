from sqlalchemy import create_engine, text
from config import settings

# 连接到管理员数据库
ADMIN_DATABASE_URL = f"mysql+pymysql://{settings.DATABASE_USER}:{settings.DATABASE_PASSWORD}@{settings.DATABASE_HOST}:{settings.DATABASE_PORT}/{settings.ADMIN_DATABASE_NAME}"
admin_engine = create_engine(ADMIN_DATABASE_URL)

print("测试数据库连接和查询...")
print(f"管理员数据库名称: {settings.ADMIN_DATABASE_NAME}")
print(f"查询条件: phone = '{settings.ROOT_ADMIN_PHONE}', user_type = 'admin'")

try:
    with admin_engine.connect() as conn:
        # 测试连接
        conn.execute(text("SELECT 1"))
        print("数据库连接成功！")
        
        # 测试查询
        result = conn.execute(
            text("SELECT user_id, username, phone, user_type FROM users WHERE phone = :phone AND user_type = 'admin'"),
            {"phone": settings.ROOT_ADMIN_PHONE}
        ).fetchone()
        
        if result:
            print(f"查询成功！找到用户: ID={result[0]}, 用户名={result[1]}, 手机号={result[2]}, 类型={result[3]}")
        else:
            print("查询失败！未找到用户")
            
            # 尝试查询所有用户
            all_users = conn.execute(text("SELECT user_id, username, phone, user_type FROM users")).fetchall()
            print("所有用户:")
            for user in all_users:
                print(f"ID={user[0]}, 用户名={user[1]}, 手机号={user[2]}, 类型={user[3]}")
            
            # 尝试使用不同的查询方式
            result_like = conn.execute(
                text("SELECT user_id, username, phone, user_type FROM users WHERE phone LIKE :phone"),
                {"phone": f"%{settings.ROOT_ADMIN_PHONE}%"}
            ).fetchall()
            print(f"使用 LIKE 查询结果: {result_like}")
except Exception as e:
    print(f"测试失败: {e}")

print("测试完成！")