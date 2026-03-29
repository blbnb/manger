from sqlalchemy.orm import Session
from database import get_admin_db
from config import settings
from models.user import User

print("测试 admin_login 流程...")
print(f"ROOT_ADMIN_PHONE: {settings.ROOT_ADMIN_PHONE}")
print(f"ROOT_ADMIN_PASSWORD: {settings.ROOT_ADMIN_PASSWORD}")

# 模拟获取数据库会话
db_generator = get_admin_db()
db = next(db_generator)

try:
    # 测试数据库会话
    print("获取数据库会话成功")
    
    # 测试查询用户
    user = db.query(User).filter(
        User.phone == settings.ROOT_ADMIN_PHONE,
        User.user_type == "admin",
    ).first()
    
    if user:
        print(f"查询到用户: ID={user.user_id}, 用户名={user.username}, 手机号={user.phone}, 类型={user.user_type}")
    else:
        print("未查询到用户")
        
        # 尝试查询所有用户
        all_users = db.query(User).all()
        print(f"数据库中共有 {len(all_users)} 个用户")
        for u in all_users:
            print(f"ID={u.user_id}, 用户名={u.username}, 手机号={u.phone}, 类型={u.user_type}")
        
        # 尝试使用不同的查询条件
        user_by_username = db.query(User).filter(
            User.username == settings.ROOT_ADMIN_USERNAME,
            User.user_type == "admin",
        ).first()
        print(f"按用户名查询结果: {user_by_username}")
finally:
    # 关闭数据库会话
    db_generator.close()

print("测试完成！")