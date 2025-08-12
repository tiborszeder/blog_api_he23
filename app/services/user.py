from fastapi import HTTPException
from app.database import SessionDep
from app.models.user import User
from app.schemas.user import UserCreate, UserAuth
from sqlmodel import select
from sqlalchemy.exc import IntegrityError


def create_user(user: UserCreate, session: SessionDep) -> User:
    db_user = User.model_validate(user)
    try:
        session.add(db_user)
        session.commit()
        session.refresh(db_user)
    except IntegrityError:
        raise HTTPException(status_code=409, detail="Email is already taken.")
    return db_user

def get_users(session: SessionDep, offset: int = 0, limit: int = 100) -> list[User]:
    users = session.exec(select(User).offset(offset).limit(limit)).all()
    return users

def get_user_by_id(user_id: int, session: SessionDep) -> User:
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

def delete_user(user_id: int, session: SessionDep) -> dict:
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    session.delete(user)
    session.commit()
    return {"ok": True}

def authenticate_user(email: str, password: str, session: SessionDep) -> User:
    db_user = session.exec(select(User).where(User.email == email)).first()
    if not db_user or not db_user.password == password:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    return db_user