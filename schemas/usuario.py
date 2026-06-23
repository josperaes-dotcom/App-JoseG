from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    email: EmailStr

    username: str = Field(
        ...,
        min_length=5,
        max_length=15
    )

    role: Optional[str] = "aprendiz"


class UserCreate(UserBase):
    password: str = Field(
        ...,
        min_length=10,
        example="Jose123456"
    )


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    username: Optional[str] = None
    password: Optional[str] = None
    role: Optional[str] = None


class UserOut(UserBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True