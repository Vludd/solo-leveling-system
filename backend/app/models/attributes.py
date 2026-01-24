from uuid import uuid4
from uuid import UUID as PyUUID

from datetime import datetime, timezone

from sqlalchemy import ForeignKey, Integer, DateTime, String, VARCHAR, TEXT
from sqlalchemy import UUID as PGUUID
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.database.mixins import TimestampedMixin, PublicIDMixin


# "Strength"
# "Creativity"
# "Communication"
# "Discipline"
# "Intelligence"

FK_users_id = "users.id"

class SystemAttributes(Base, TimestampedMixin, PublicIDMixin):
    __tablename__ = "system_attributes"

    pass
