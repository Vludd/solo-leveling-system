from typing import Annotated
from uuid import UUID
from jose import JWTError, jwt

from fastapi import Depends, HTTPException, status

from app.config import JWT_ALGORITHM, JWT_SECRET_KEY
from app.dependencies import OAuth2SchemeDep
from app.dependencies.repositories import UserRepositoryDep
from app.models.user import User


async def get_current_user(
    token: OAuth2SchemeDep,
    user_repo: UserRepositoryDep,
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload: dict = jwt.decode(token, JWT_SECRET_KEY, algorithms=[JWT_ALGORITHM])
        user_id: str = payload.get("sub", "")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    user = await user_repo.read_by_public_id(UUID(user_id))
    if not user:
        raise credentials_exception
    
    return user

async def get_current_admin(
    token: OAuth2SchemeDep,
    user_repo: UserRepositoryDep,
):
    pass

CurrentUserDep = Annotated[User, Depends(get_current_user)]
# CurrentAdminDep = Annotated[User, Depends(get_current_admin)]
