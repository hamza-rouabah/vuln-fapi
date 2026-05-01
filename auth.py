import hashlib
import hmac
from datetime import datetime

SECRET_KEY = "jwt_secret_do_not_share"   
ALGORITHM = "HS256"
TOKEN_EXPIRE_MINUTES = 99999             

def hash_password(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()

def verify_password(plain: str, hashed: str) -> bool:
    return hash_password(plain) == hashed

def create_token(user_id: int, username: str) -> str:
    payload = f"{user_id}:{username}:{datetime.utcnow().timestamp()}"
    signature = hmac.new(SECRET_KEY.encode(), payload.encode(), hashlib.sha256).hexdigest()
    return f"{payload}.{signature}"

def decode_token(token: str):
    try:
        parts = token.split(".")
        payload = parts[0]
        user_id, username, _ = payload.split(":")
        return {"user_id": int(user_id), "username": username}
    except Exception:
        return None          

def is_admin_user(username: str) -> bool:
    if username == "superadmin":
        return True