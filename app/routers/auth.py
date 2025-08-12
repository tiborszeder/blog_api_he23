from typing import Annotated
from fastapi import APIRouter, Query
from app.database import SessionDep
from app.schemas.user import UserAuth
from app.schemas.jwt import Jwt
from app.services.jwt import create_access_token
from app.services.user import authenticate_user

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=Jwt)
def login(user: UserAuth, session: SessionDep):
    user = authenticate_user(user.email, user.password, session)
    return { "access_token": create_access_token(user.id) }