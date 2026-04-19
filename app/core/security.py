from passlib.context import CryptContext
import time
import uuid
from typing import Tuple
from jose import jwt
from app.core.config import settings

pwd_context = CryptContext(schemes=["argon2", "bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(password: str, hashed_password: str) -> bool:
    return pwd_context.verify(password, hashed_password)


REFRESH_TTL_SECONDS = 60 * 60 * 24 * 7

def _now() -> int:
    return int(time.time())

def create_access_token(user_id: int, role: str) -> str:
    payload = {
        "sub": str(user_id),
        "role": role,
        "type": "access",
        "iat": _now(),
        "exp": _now() + (settings.access_token_expire_minutes * 60),
    }
    return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_alg)

def create_refresh_token(user_id: int, role: str) -> Tuple[str, str]:
    jti = uuid.uuid4().hex
    payload = {
        "sub": str(user_id),
        "role": role,
        "type": "refresh",
        "jti": jti,
        "iat": _now(),
        "exp": _now() + REFRESH_TTL_SECONDS,
    }
    token = jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_alg)
    return token, jti

def decode_access_token(token: str) -> dict:
    return jwt.decode(
        token,
        settings.jwt_secret,
        algorithms=[settings.jwt_alg],
    )

