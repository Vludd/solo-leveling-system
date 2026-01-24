from fastapi import HTTPException

from app.dependencies.repositories import ProfileRepositoryDep
from app.models.profile import Profile as MProfile


class ProfileService:
    def __init__(self, repo: ProfileRepositoryDep):
        self.repo = repo
