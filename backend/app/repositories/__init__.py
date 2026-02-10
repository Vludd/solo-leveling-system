from typing import Generic, Protocol, TypeVar, Type
from sqlalchemy import desc, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import Mapped
from datetime import datetime

from app.core.exceptions import CreateError, NotFoundError, UpdateError


class RepositoryModel(Protocol):
    id: Mapped[int]
    created_at: Mapped[datetime]
    updated_at: Mapped[datetime]
    
T = TypeVar("T", bound=RepositoryModel)

class BaseRepository(Generic[T]):
    def __init__(self, session: AsyncSession, model: Type[T]):
        self.session: AsyncSession = session
        self.model: Type[T] = model
        
    async def create(self, data: dict) -> T:
        instance = self.model(**data)
        self.session.add(instance)
        try:
            await self.session.commit()
            await self.session.refresh(instance)
        except Exception as e:
            await self.session.rollback()
            raise CreateError() from e
        return instance
        
    async def read(self, id) -> T | None:
        stmt = select(self.model).where(self.model.id == id)
        result = await self.session.execute(stmt)
        
        instance = result.scalar_one_or_none()
        if not instance:
            raise NotFoundError()
        
        return instance
    
    async def read_all(self, reverse: bool = False):
        stmt = select(self.model).order_by(
            desc(self.model.created_at) if reverse else self.model.created_at
        )
        result = await self.session.execute(stmt)
        return result.scalars().all()
        
    async def update(self, id: int, data: dict) -> T | None:
        stmt = select(self.model).where(self.model.id == id)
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
        
    async def soft_delete(self, id):
        pass
        
    async def hard_delete(self, id):
        pass
    
