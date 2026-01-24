from fastapi import APIRouter, Depends

from app.dependencies.access import CurrentUserDep


router = APIRouter()

@router.get("/me")
async def me(current_user: CurrentUserDep):
    return current_user
