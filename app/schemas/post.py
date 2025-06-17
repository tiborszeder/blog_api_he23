from datetime import datetime
from pydantic import BaseModel
from app.schemas.user import UserPublic

class PostBase(BaseModel):
    title: str
    content: str

class PostCreate(PostBase):
    user_id: int

class PostPublic(PostBase):
    id: int
    user: UserPublic
    created_at: datetime