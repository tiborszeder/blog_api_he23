import jwt
key = "secret"

def create_jwt(user_id: int):
    encoded = jwt.encode({"user_id": user_id}, key, algorithm="HS256")
    return encoded
