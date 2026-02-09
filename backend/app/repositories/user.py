from uuid import UUID
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories import BaseRepository
from app.models import User as MUser
from app.models import Profile as MProfile


class UserRepository(BaseRepository[MUser]):
    def __init__(self, session: AsyncSession):
        super().__init__(session, MUser)
        
    async def create_with_profile(self, data: dict) -> MUser:
        user = self.model(**data)
        user.profile = MProfile()
        
        self.session.add(user)
        try:
            await self.session.commit()
            await self.session.refresh(user)
        except Exception:
            await self.session.rollback()
            raise
        
        return user

    async def read_by_public_id(self, uuid: UUID) -> MUser | None:
        stmt = select(self.model).where(self.model.public_id == uuid)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def read_by_username(self, username: str) -> MUser | None:
        stmt = select(self.model).where(self.model.username == username)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
