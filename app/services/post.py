from fastapi import HTTPException
from sqlmodel import select
from app.database import SessionDep
from app.models.post import Post
from app.models.user import User
from app.schemas.post import PostCreate


def create_post(post: PostCreate, user: User, session: SessionDep) -> Post:
    db_post = Post(
        title=post.title,
        content=post.content,
        user_id=user.id,
    )
    session.add(db_post)
    session.commit()
    session.refresh(db_post)
    return db_post

def get_posts(session: SessionDep, offset: int = 0, limit: int = 100) -> list[Post]:
    posts = session.exec(select(Post).offset(offset).limit(limit)).all()
    return posts

def get_post(post_id: int, session: SessionDep) -> Post:
    post = session.exec(select(Post).where(Post.id == post_id)).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

def delete_post(post_id: int, session: SessionDep) -> dict:
    post = session.get(Post, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    session.delete(post)
    session.commit()
    return {"ok": True}