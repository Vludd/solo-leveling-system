from fastapi import HTTPException

from app.dependencies.repositories import UserRepositoryDep
from app.models.user import User as MUser


class UserService:
    def __init__(self, repo: UserRepositoryDep):
        self.repo = repo
