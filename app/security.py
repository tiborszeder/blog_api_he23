from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi import Depends

from app.database import SessionDep
from app.services.jwt import decode_access_token
from app.services.user import get_user_by_id

def token_auth(
        session: SessionDep,
        access_token: HTTPAuthorizationCredentials = Depends(HTTPBearer())):
    decoded_access_token = decode_access_token(access_token.credentials)
    user_id = decoded_access_token["user_id"]
    user = get_user_by_id(user_id, session)
    return user
