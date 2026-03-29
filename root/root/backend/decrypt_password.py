from cryptography.fernet import Fernet
import base64

class PasswordDecryptor:
    def __init__(self, key):
        self.key = key.encode()
        self.fernet = Fernet(self.key)
    
    def decrypt(self, encrypted_password):
        """解密密码"""
        encrypted = base64.b64decode(encrypted_password.encode())
        decrypted = self.fernet.decrypt(encrypted)
        return decrypted.decode()

# 示例使用
if __name__ == "__main__":
    # 替换为实际的密钥和加密密码
    key = "cRC1bB3Fo_F_OKNushSmX-PJM3aj-QhMm-7pp0iTC4I="
    encrypted_password = "Z0FBQUFBQnB2UU9jWUxGM2VnTGV4UGpWdDNaMlhkQ0pFSUdsUGFrMnZRcmhSZmxQbHJMWl9ic0hlSURlcE1ONmxYRjRXSGptcWJnNmNGQUtfb012b0FZNG9COTVpVjFIeHc9PQ=="
    
    decryptor = PasswordDecryptor(key)
    decrypted_password = decryptor.decrypt(encrypted_password)
    
    print(f"加密密码: {encrypted_password}")
    print(f"解密后: {decrypted_password}")
