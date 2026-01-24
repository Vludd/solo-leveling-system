from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models import Profile

from sqlalchemy import VARCHAR, TEXT
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.mixins import BaseMixin, PublicIDMixin, TimestampedMixin

from app.database import Base


class User(Base, BaseMixin, PublicIDMixin, TimestampedMixin):
    __tablename__ = "users"
    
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
    
    profile: Mapped["Profile"] = relationship(
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan",
    )
