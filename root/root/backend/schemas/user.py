from pydantic import BaseModel, Field, model_validator
from typing import Optional, Literal
from datetime import datetime


class UserBase(BaseModel):
    username: Optional[str] = None
    phone: str
    email: Optional[str] = None
    real_name: Optional[str] = None
    name: Optional[str] = None
    avatar_url: Optional[str] = None
    user_type: Optional[str] = "seller"
    
    @model_validator(mode='before')
    @classmethod
    def validate_model(cls, data):
        if isinstance(data, dict):
            if data.get('username') is None and data.get('phone') is not None:
                data['username'] = data['phone']
            if data.get('real_name') is None and data.get('name') is not None:
                data['real_name'] = data['name']
        return data


class UserCreate(UserBase):
    password: str = Field(..., min_length=6)
    user_type: Optional[str] = "seller"


class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None
    real_name: Optional[str] = None
    avatar_url: Optional[str] = None
    password: Optional[str] = Field(None, min_length=6)
    user_type: Optional[str] = None


class UserResponse(UserBase):
    user_id: int
    user_status: int
    user_type: str
    register_time: datetime
    last_login_time: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class LoginRequest(BaseModel):
    phone: str
    password: str
    user_type: Optional[str] = None


class AdminLoginRequest(BaseModel):
    username: Optional[str] = None
    phone: Optional[str] = None
    password: str


class ChangePasswordRequest(BaseModel):
    old_password: str
    new_password: str = Field(..., min_length=6)


class Token(BaseModel):
    access_token: str
    token_type: str
    user_id: int
    user_type: str
