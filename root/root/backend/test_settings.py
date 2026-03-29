from config import settings

print("测试 settings 对象加载...")
print(f"ROOT_ADMIN_USERNAME: {settings.ROOT_ADMIN_USERNAME}")
print(f"ROOT_ADMIN_PHONE: {settings.ROOT_ADMIN_PHONE}")
print(f"ROOT_ADMIN_PASSWORD: {settings.ROOT_ADMIN_PASSWORD}")
print(f"ADMIN_DATABASE_NAME: {settings.ADMIN_DATABASE_NAME}")
print(f"DATABASE_HOST: {settings.DATABASE_HOST}")
print(f"DATABASE_PORT: {settings.DATABASE_PORT}")
print(f"DATABASE_USER: {settings.DATABASE_USER}")

print("测试完成！")