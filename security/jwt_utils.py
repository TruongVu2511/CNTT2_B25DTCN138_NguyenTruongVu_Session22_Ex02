import jwt
import os
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv

load_dotenv()
SECRET_KEY = os.getenv("MEDCARE_SECRET_KEY", "defaultsecret")
ALGORITHM = "HS256"

def create_access_token(username: str, role: str, expires_minutes: int = 20):
    now = datetime.now(timezone.utc)
    expire_time = now + timedelta(minutes=expires_minutes)
    payload = {
        "sub": username,
        "role": role,
        "iat": now.timestamp(),
        "exp": expire_time
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def decode_access_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise Exception("Token đã hết hạn")
    except jwt.InvalidTokenError:
        raise Exception("Token không hợp lệ")
