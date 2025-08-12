from typing import Annotated
from fastapi import APIRouter, Query
from app.database import SessionDep
from app.schemas.user import UserCreate, UserPublic
from app.services.user import (
    create_user as create_user_service,
    get_users as get_user_service,
    delete_user as delete_user_service
)
from app.security import token_auth
from app.models.user import User
from fastapi import Depends

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/", response_model=UserPublic, status_code=201)
def create_user(user: UserCreate, session: SessionDep):
    return create_user_service(user, session)


@router.get("/", response_model=list[UserPublic])
def get_users(
    session: SessionDep,
    user: User = Depends(token_auth),
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100,
):
    return get_user_service(session, offset, limit)
    

@router.delete("/{user_id}")
def delete_user(user_id: int, session: SessionDep):
    return delete_user_service(user_id, session)