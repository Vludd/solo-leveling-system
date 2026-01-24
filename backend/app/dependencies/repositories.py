from typing import Annotated
from fastapi import Depends

from app.dependencies import DBSessionDep
from app.repositories.user import UserRepository
from app.repositories.profile import ProfileRepository


def get_user_repository(session: DBSessionDep) -> UserRepository: return UserRepository(session)
UserRepositoryDep = Annotated[UserRepository, Depends(get_user_repository)]

def get_profile_repository(session: DBSessionDep) -> ProfileRepository: return ProfileRepository(session)
ProfileRepositoryDep = Annotated[ProfileRepository, Depends(get_profile_repository)]
