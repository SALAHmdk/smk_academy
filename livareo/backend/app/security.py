"""Mots de passe (Argon2id), jetons JWT et limitation des tentatives de connexion."""
import time
from collections import defaultdict, deque
from datetime import datetime, timedelta, timezone

import jwt
from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from .config import get_settings
from .db import get_db
from .models import User

_hasher = PasswordHasher()
_bearer = HTTPBearer(auto_error=False)
# Hachage factice : temps de réponse identique que l'e-mail existe ou non.
_DUMMY_HASH = _hasher.hash("livareo-dummy-password")


def hash_password(password: str) -> str:
    return _hasher.hash(password)


def verify_password(password: str, password_hash: str | None) -> bool:
    try:
        return _hasher.verify(password_hash or _DUMMY_HASH, password) and password_hash is not None
    except (VerificationError, InvalidHashError):
        return False


def create_token(user: User) -> str:
    s = get_settings()
    now = datetime.now(timezone.utc)
    payload = {"sub": str(user.id), "iat": now, "exp": now + timedelta(hours=s.jwt_ttl_hours), "iss": "livareo"}
    return jwt.encode(payload, s.jwt_secret, algorithm="HS256")


def current_user(creds: HTTPAuthorizationCredentials | None = Depends(_bearer), db: Session = Depends(get_db)) -> User:
    unauthorized = HTTPException(status.HTTP_401_UNAUTHORIZED, "Session invalide ou expirée", headers={"WWW-Authenticate": "Bearer"})
    if creds is None:
        raise unauthorized
    try:
        payload = jwt.decode(creds.credentials, get_settings().jwt_secret, algorithms=["HS256"], issuer="livareo", options={"require": ["exp", "sub"]})
    except jwt.PyJWTError:
        raise unauthorized from None
    user = db.get(User, int(payload["sub"]))
    if user is None or not user.active:
        raise unauthorized
    return user


class LoginLimiter:
    """Limite simple en mémoire (par instance) : N tentatives par minute et par clé."""

    def __init__(self) -> None:
        self._hits: dict[str, deque[float]] = defaultdict(deque)

    def check(self, key: str, limit: int) -> bool:
        q = self._hits[key]
        t = time.monotonic()
        while q and t - q[0] > 60:
            q.popleft()
        if len(q) >= limit:
            return False
        q.append(t)
        return True

    def reset(self) -> None:
        self._hits.clear()


limiter = LoginLimiter()
