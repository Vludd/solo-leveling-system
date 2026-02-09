from typing import Annotated
from fastapi import Depends

from app.dependencies import DBSessionDep
from app.repositories.user import UserRepository
from app.repositories.profile import ProfileRepository
from app.repositories.quest import QuestRepository


def get_user_repository(session: DBSessionDep) -> UserRepository: return UserRepository(session)
UserRepositoryDep = Annotated[UserRepository, Depends(get_user_repository)]

def get_profile_repository(session: DBSessionDep) -> ProfileRepository: return ProfileRepository(session)
ProfileRepositoryDep = Annotated[ProfileRepository, Depends(get_profile_repository)]

def get_quest_repository(session: DBSessionDep) -> QuestRepository: return QuestRepository(session)
QuestRepositoryDep = Annotated[QuestRepository, Depends(get_quest_repository)]
