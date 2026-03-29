from cryptography.fernet import Fernet
import base64
import os

class PasswordEncryptor:
    def __init__(self, key=None):
        if key:
            self.key = key.encode()
        else:
            # 生成新的密钥
            self.key = Fernet.generate_key()
        self.fernet = Fernet(self.key)
    
    def encrypt(self, password):
        """加密密码"""
        encrypted = self.fernet.encrypt(password.encode())
        return base64.b64encode(encrypted).decode()
    
    def decrypt(self, encrypted_password):
        """解密密码"""
        encrypted = base64.b64decode(encrypted_password.encode())
        decrypted = self.fernet.decrypt(encrypted)
        return decrypted.decode()
    
    def get_key(self):
        """获取密钥"""
        return self.key.decode()

if __name__ == "__main__":
    # 生成新的加密器
    encryptor = PasswordEncryptor()
    
    # 加密示例密码
    password = "123456"
    encrypted = encryptor.encrypt(password)
    decrypted = encryptor.decrypt(encrypted)
    
    print(f"原始密码: {password}")
    print(f"加密后: {encrypted}")
    print(f"解密后: {decrypted}")
    print(f"密钥: {encryptor.get_key()}")
