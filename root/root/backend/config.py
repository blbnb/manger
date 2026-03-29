from pydantic_settings import BaseSettings
from decrypt_password import PasswordDecryptor


class Settings(BaseSettings):
    DATABASE_HOST: str = "localhost"
    DATABASE_PORT: int = 3306
    DATABASE_USER: str = "root"
    DATABASE_PASSWORD_ENCRYPTED: str = "Z0FBQUFBQnB2UU9jWUxGM2VnTGV4UGpWdDNaMlhkQ0pFSUdsUGFrMnZRcmhSZmxQbHJMWl9ic0hlSURlcE1ONmxYRjRXSGptcWJnNmNGQUtfb012b0FZNG9COTVpVjFIeHc9PQ=="
    DATABASE_ENCRYPTION_KEY: str = "cRC1bB3Fo_F_OKNushSmX-PJM3aj-QhMm-7pp0iTC4I="
    
    # 管理员数据库
    ADMIN_DATABASE_NAME: str = "bookstore_admin"
    
    # 商家数据库
    BUSINESS_DATABASE_NAME: str = "bookstore_business"
    
    # 默认数据库（用于向后兼容）
    DATABASE_NAME: str = "bookstore"
    
    SECRET_KEY: str = "your-secret-key-here"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Root（@root）唯一登录凭证：关闭自助注册后仅允许此账号登录管理端
    ROOT_ADMIN_USERNAME: str = "admin"
    ROOT_ADMIN_PHONE: str = "123456789"
    ROOT_ADMIN_PASSWORD: str = "123456"
    
    CORS_ORIGINS: list = ["http://localhost:5173", "http://localhost:3000"]
    
    class Config:
        env_file = ".env"
    
    @property
    def DATABASE_PASSWORD(self):
        """获取解密后的数据库密码"""
        decryptor = PasswordDecryptor(self.DATABASE_ENCRYPTION_KEY)
        return decryptor.decrypt(self.DATABASE_PASSWORD_ENCRYPTED)


settings = Settings()
