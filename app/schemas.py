from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    username: str
    email: str
    password: str = Field(..., max_length=72)

class User(BaseModel):
    id: int
    username: str
    email: str

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

class CategoryCreate(BaseModel):
    name: str

class Category(BaseModel):
    id: int
    name: str
    user_id: int

    class Config:
        orm_mode = True

class ExpenseCreate(BaseModel):
    amount: float
    description: str
    category_id: int

class Expense(BaseModel):
    id: int
    amount: float
    description: str
    date: datetime
    category_id: int
    user_id: int

    class Config:
        orm_mode = True