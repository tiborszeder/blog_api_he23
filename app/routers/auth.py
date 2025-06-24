from typing import Annotated
from fastapi import APIRouter, Query
from app.database import SessionDep
from app.schemas.user import UserAuth, UserPublic
from app.services.user import authenticate_user

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=UserPublic)
def login(user: UserAuth, session: SessionDep):
    return authenticate_user(user.email, user.password, session)
