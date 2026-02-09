from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from app.models import Skill

from datetime import datetime

from sqlalchemy import ForeignKey, Integer, DateTime, VARCHAR, Text
from sqlalchemy import Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.database.mixins import BaseMixin, PublicIDMixin, TimestampedMixin

from app.types.quest import QuestDifficulty, QuestStatus, QuestType


FK_users_id = "users.id"
FK_skills_id = "skills.id"

class Quest(Base, BaseMixin, PublicIDMixin, TimestampedMixin):
    __tablename__ = "quests"

    user_id: Mapped[int] = mapped_column(
        ForeignKey(FK_users_id, ondelete="CASCADE"),
        nullable=False
    )

    skill_id: Mapped[int] = mapped_column(
        ForeignKey(FK_skills_id),
        nullable=False
    )

    title: Mapped[str] = mapped_column(
        VARCHAR(128),
        nullable=False
    )

    description: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True
    )

    status: Mapped[QuestStatus] = mapped_column(
        SAEnum(QuestStatus, name="quest_status"),
        nullable=False,
        default=QuestStatus.active
    )
    
    type: Mapped[QuestType] = mapped_column(
        SAEnum(QuestType, name="quest_type"),
        nullable=False,
        default=QuestType.base
    )

    difficulty: Mapped[QuestDifficulty] = mapped_column(
        SAEnum(QuestDifficulty, name="quest_difficulty"),
        nullable=False,
        default=QuestDifficulty.trivial
    )

    started_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    completed_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )
    
    skill: Mapped["Skill"] = relationship(
        "Skill",
        back_populates="quests",
        lazy="joined"
    )
