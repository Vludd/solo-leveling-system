from typing import Annotated

from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer

from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session


DBSessionDep = Annotated[AsyncSession, Depends(get_session)]

OAUTH2_SCHEME = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

OAuth2SchemeDep = Annotated[str, Depends(OAUTH2_SCHEME)]
