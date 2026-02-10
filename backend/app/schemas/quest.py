from datetime import datetime
from uuid import UUID
from fastapi import Form
from pydantic import Field
from typing import Optional
from app.schemas import BaseConfig
from app.schemas.skill import SkillRead
from app.types.quest import QuestType, QuestDifficulty, QuestStatus


class QuestCreate(BaseConfig):
    skill_id: int = Field(..., examples=[1])
    title: str = Field(..., examples=["Example quest"])
    description: str = Field(..., examples=["Example quest description"])
    type: Optional[QuestType] = Field(examples=[QuestType.daily], )
    difficulty: Optional[QuestDifficulty] = Field(examples=[QuestDifficulty.easy])

class QuestUpdate(BaseConfig):
    skill_id: Optional[int] = None
    title: Optional[str] = None
    description: Optional[str] = None
    type: Optional[QuestType] = None
    difficulty: Optional[QuestDifficulty] = None

class QuestRead(BaseConfig):
    public_id: UUID
    title: str
    description: str
    status: str
    type: str
    difficulty: str
    started_at: Optional[datetime]
    completed_at: Optional[datetime]
    skill: SkillRead
