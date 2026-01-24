from uuid import uuid4, UUID as PyUUID
from datetime import datetime

from sqlalchemy import Integer, DateTime, UUID as PGUUID, func
from sqlalchemy.orm import Mapped, declared_attr, mapped_column


class BaseMixin:
    @declared_attr
    def id(cls) -> Mapped[int]:
        return mapped_column(Integer, primary_key=True, index=True)

class PublicIDMixin:
    @declared_attr
    def public_id(cls) -> Mapped[PyUUID]:
        return mapped_column(PGUUID(as_uuid=True), unique=True, index=True, nullable=False, default=uuid4)

class TimestampedMixin:
    @declared_attr
    def created_at(cls) -> Mapped[datetime]:
        return mapped_column(
            DateTime(timezone=True), 
            server_default=func.now(), 
            nullable=False
        )

    @declared_attr
    def updated_at(cls) -> Mapped[datetime]:
        return mapped_column(
            DateTime(timezone=True), 
            server_default=func.now(),
            onupdate=func.now(), 
            nullable=False
        )