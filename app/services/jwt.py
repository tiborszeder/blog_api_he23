from fastapi import HTTPException
import jwt
key = "secret"

def create_access_token(user_id: int):
    encoded = jwt.encode({"user_id": user_id}, key, algorithm="HS256")
    return encoded

def decode_access_token(token: str):
    try:
        decoded = jwt.decode(token, key, algorithms=["HS256"])
        return decoded
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")