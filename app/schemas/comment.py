from pydantic import BaseModel
from app.schemas.post import PostPublic
from app.schemas.user import UserPublic

class CommentBase(BaseModel):
    content: str

class CommentCreate(CommentBase):
    post_id: int
    user_id: int

class CommentPublic(CommentBase):
    id: int
    post: PostPublic
    user: UserPublic
