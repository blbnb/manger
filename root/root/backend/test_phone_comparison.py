from config import settings

print("测试手机号比较...")
print(f"settings.ROOT_ADMIN_PHONE: '{settings.ROOT_ADMIN_PHONE}'")
print(f"类型: {type(settings.ROOT_ADMIN_PHONE)}")
print(f"长度: {len(settings.ROOT_ADMIN_PHONE)}")

# 测试不同输入值
input_phones = ["123456789", " 123456789 ", "123456789\n"]

for phone in input_phones:
    print(f"\n输入手机号: '{phone}'")
    print(f"类型: {type(phone)}")
    print(f"长度: {len(phone)}")
    print(f"与 settings.ROOT_ADMIN_PHONE 比较: {phone == settings.ROOT_ADMIN_PHONE}")
    print(f"去除空格后比较: {phone.strip() == settings.ROOT_ADMIN_PHONE}")

# 测试从环境变量加载
print("\n检查环境变量...")
import os
print(f"环境变量中 ROOT_ADMIN_PHONE: {os.getenv('ROOT_ADMIN_PHONE')}")

print("测试完成！")