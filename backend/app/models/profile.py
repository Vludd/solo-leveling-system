from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models import User

from uuid import uuid4
from uuid import UUID as PyUUID

from datetime import datetime, timezone

from sqlalchemy import ForeignKey, Integer, DateTime, String, VARCHAR, TEXT
from sqlalchemy import UUID as PGUUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.database.mixins import BaseMixin, TimestampedMixin


FK_users_id = "users.id"

class Profile(Base):
    __tablename__ = "profiles"
    
    id = BaseMixin.id
    
    user_id: Mapped[int] = mapped_column(
        Integer, ForeignKey(FK_users_id, ondelete="CASCADE"), 
        unique=True,
        nullable=False,
    )
    
    nickname: Mapped[str | None] = mapped_column(
        VARCHAR(32),
        nullable=True
    )
    
    avatar_url: Mapped[str | None] = mapped_column(
        TEXT,
        nullable=True
    )
    
    created_at = TimestampedMixin.created_at
    updated_at = TimestampedMixin.updated_at
    
    user: Mapped["User"] = relationship(
        back_populates="profile",
    )
