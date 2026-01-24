from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session
from app.repositories.user import UserRepository


class RepoProvider:
    def __init__(
        self,
        session: AsyncSession = Depends(get_session),
    ):
        self.users = UserRepository(session)
