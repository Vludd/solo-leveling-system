from uuid import UUID
from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundError, UpdateError, DeleteError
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

    async def read_by_public_id(self, user_id: int, public_id: UUID) -> MQuest | None:
        stmt = select(self.model).where(
            self.model.user_id == user_id,
            self.model.public_id == public_id,
        )
        result = await self.session.execute(stmt)
        
        instance = result.scalar_one_or_none()
        if not instance:
            raise NotFoundError()
        
        return instance
    
    async def update_by_public_id(self, user_id: int, public_id: UUID, data: dict) -> MQuest | None:
        stmt = select(self.model).where(
            self.model.user_id == user_id,
            self.model.public_id == public_id,
        )
        result = await self.session.execute(stmt)
        
        instance = result.scalar_one_or_none()
        if not instance:
            raise NotFoundError()

        for field, value in data.items():
            if hasattr(instance, field):
                setattr(instance, field, value)

        self.session.add(instance)
        try:
            await self.session.commit()
            await self.session.refresh(instance)
        except Exception as e:
            await self.session.rollback()
            raise UpdateError() from e
        
        return instance
    
    async def hard_delete_by_public_id(self, user_id: int, public_id: UUID):
        stmt = select(self.model).where(
            self.model.user_id == user_id,
            self.model.public_id == public_id,
        )
        result = await self.session.execute(stmt)
        
        instance = result.scalar_one_or_none()
        if not instance:
            raise NotFoundError()

        await self.session.delete(instance)
        try:
            await self.session.commit()
        except Exception as e:
            await self.session.rollback()
            raise DeleteError() from e
