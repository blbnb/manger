from routers.users import settings

print("测试 users.py 中的 settings 对象...")
print(f"ROOT_ADMIN_USERNAME: {settings.ROOT_ADMIN_USERNAME}")
print(f"ROOT_ADMIN_PHONE: {settings.ROOT_ADMIN_PHONE}")
print(f"ROOT_ADMIN_PASSWORD: {settings.ROOT_ADMIN_PASSWORD}")
print(f"ADMIN_DATABASE_NAME: {settings.ADMIN_DATABASE_NAME}")

print("测试完成！")