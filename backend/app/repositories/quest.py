from uuid import UUID
from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories import BaseRepository
from app.models import Quest as MQuest


class QuestRepository(BaseRepository[MQuest]):
    def __init__(self, session: AsyncSession):
        super().__init__(session, MQuest)
        
    async def read_all_by_user_id(self, user_id: int, reverse: bool = False):
        stmt = select(self.model).where(self.model.user_id == user_id).order_by(
            desc(self.model.created_at) 
            if reverse else self.model.created_at
        )
        result = await self.session.execute(stmt)
        return result.scalars().all()

    async def read_by_public_id(self, uuid: UUID) -> MQuest | None:
        stmt = select(self.model).where(self.model.public_id == uuid)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
