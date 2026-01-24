from fastapi import Form
from pydantic import Field
from typing import Optional
from app.schemas import BaseConfig


class CreateProfile(BaseConfig):
    user_id: int
    nickname: Optional[str]
    avatar_url: Optional[str]
