from datetime import datetime
from uuid import UUID
from fastapi import Form
from pydantic import Field
from typing import Optional
from app.schemas import BaseConfig
from app.types.quest import QuestType, QuestDifficulty, QuestStatus

from app.models import Skill


class SkillRead(BaseConfig):
    code: str
    name: str
    max_level: int
