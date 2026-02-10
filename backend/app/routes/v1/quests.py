from uuid import UUID

from fastapi import APIRouter, Depends

from app.dependencies.access import CurrentUserDep
from app.services.quest import QuestService
from app.schemas.quest import (
    QuestCreate as SQuestCreate,
    QuestRead as SQuestRead,
    QuestUpdate as SQuestUpdate
)


router = APIRouter()

@router.post("", response_model=SQuestRead)
async def create_quest(
    data: SQuestCreate,
    current_user: CurrentUserDep,
    service: QuestService = Depends()
):
    return await service.create(current_user, data)

@router.get("", response_model=list[SQuestRead])
async def read_quests(
    current_user: CurrentUserDep,
    service: QuestService = Depends()
):
    return await service.read_all(current_user)

@router.get("/{public_id}", response_model=SQuestRead)
async def read_quest(
    public_id: UUID,
    current_user: CurrentUserDep,
    service: QuestService = Depends()
):
    return await service.read_by_public_id(current_user, public_id)

@router.patch("/{public_id}", response_model=SQuestRead)
async def update_quest(
    public_id: UUID,
    data: SQuestUpdate,
    current_user: CurrentUserDep,
    service: QuestService = Depends()
):
    return await service.update(current_user, public_id, data)

@router.delete("/{public_id}")
async def delete_quest(
    public_id: UUID,
    current_user: CurrentUserDep,
    service: QuestService = Depends()
):
    return await service.delete(current_user, public_id)

@router.post("/{public_id}/archive")
async def archive_quest(
    public_id: UUID,
    current_user: CurrentUserDep,
    service: QuestService = Depends()
):
    pass

@router.post("/{public_id}/recovery")
async def recovery_quest(
    public_id: UUID,
    current_user: CurrentUserDep,
    service: QuestService = Depends()
):
    pass
