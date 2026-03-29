from schemas.user import AdminLoginRequest
from config import settings

print("测试 AdminLoginRequest 模型...")

# 测试不同的请求数据
request_data = [
    {"phone": "123456789", "password": "123456"},
    {"username": "admin", "password": "123456"},
    {"username": "admin", "phone": "123456789", "password": "123456"}
]

for data in request_data:
    print(f"\n测试请求数据: {data}")
    try:
        login_data = AdminLoginRequest(**data)
        print(f"解析成功: {login_data}")
        print(f"username: '{login_data.username}'")
        print(f"phone: '{login_data.phone}'")
        print(f"password: '{login_data.password}'")
        
        # 测试比较
        if login_data.phone:
            print(f"phone 与 settings.ROOT_ADMIN_PHONE 比较: {login_data.phone == settings.ROOT_ADMIN_PHONE}")
        if login_data.username:
            print(f"username 与 settings.ROOT_ADMIN_USERNAME 比较: {login_data.username == settings.ROOT_ADMIN_USERNAME}")
        print(f"password 与 settings.ROOT_ADMIN_PASSWORD 比较: {login_data.password == settings.ROOT_ADMIN_PASSWORD}")
    except Exception as e:
        print(f"解析失败: {e}")

print("测试完成！")