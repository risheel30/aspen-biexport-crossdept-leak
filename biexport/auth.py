from __future__ import annotations

from typing import Optional

from fastapi import Header, HTTPException

from . import store


def current_user(authorization: Optional[str] = Header(None)) -> store.User:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="missing or invalid authorization")
    token = authorization.split(" ", 1)[1]
    user_id = store.tokens.get(token)
    if user_id is None:
        raise HTTPException(status_code=401, detail="invalid token")
    return store.users[user_id]
