from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models import Profile

from sqlalchemy import VARCHAR, TEXT
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.mixins import BaseMixin, PublicIDMixin, TimestampedMixin

from app.database import Base


class User(Base):
    __tablename__ = "users"
    
    id = BaseMixin.id
    public_id = PublicIDMixin.public_id
    
    username: Mapped[str] = mapped_column(
        VARCHAR(255),
        nullable=False,
        index=True,
    )
    
    email: Mapped[str] = mapped_column(
        VARCHAR(255),
        nullable=True,
        default=None,
        index=True,
    )
    
    password_hash: Mapped[str] = mapped_column(
        TEXT,
        nullable=False,
    )
    
    created_at = TimestampedMixin.created_at
    updated_at = TimestampedMixin.updated_at
    
    profile: Mapped["Profile"] = relationship(
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan",
    )
