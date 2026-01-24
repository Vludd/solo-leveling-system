from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories import BaseRepository
from app.models import Profile as MProfile


class ProfileRepository(BaseRepository[MProfile]):
    def __init__(self, session: AsyncSession):
        super().__init__(session, MProfile)
