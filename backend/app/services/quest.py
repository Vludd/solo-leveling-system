from uuid import UUID

from fastapi import HTTPException

from app.core.exceptions import CreateError, DeleteError, NotFoundError, UpdateError
from app.dependencies.repositories import QuestRepositoryDep
from app.schemas.quest import (
    QuestCreate as SQuestCreate,
    QuestUpdate as SQuestUpdate
)

from app.models import User as MUser


class QuestService:
    def __init__(self, repo: QuestRepositoryDep):
        self.repo = repo

    async def read_by_public_id(self, current_user: MUser, public_id: UUID):
        user_id = current_user.id
        try:
            quest = await self.repo.read_by_public_id(user_id, public_id)
            return quest
        except NotFoundError:
            raise HTTPException(status_code=404, detail="Quest is not found!")

    async def read_all(self, current_user: MUser, reverse: bool = False):
        user_id = current_user.id
        quests = await self.repo.read_all_by_user_id(user_id, reverse)
        return quests
    
    async def create(self, current_user: MUser, data: SQuestCreate):
        user_id = current_user.id
        
        quest_data = data.model_dump()
        quest_data["user_id"] = user_id
        
        try:
            created_quest = await self.repo.create(quest_data)
            return created_quest
        except NotFoundError:
            raise HTTPException(status_code=404, detail="Quest is not found!")
        except CreateError:
            raise HTTPException(status_code=500, detail="Quest is not created!")
            
    async def update(self, current_user: MUser, public_id: UUID, data: SQuestUpdate):
        user_id = current_user.id
        try:
            updated_quest = await self.repo.update_by_public_id(
                user_id, 
                public_id, 
                data.model_dump(exclude_unset=True)
            )
            
            return updated_quest
        except NotFoundError:
            raise HTTPException(status_code=404, detail="Quest is not found!")
        except UpdateError:
            raise HTTPException(status_code=500, detail="Quest is not updated!")
        
    async def delete(self, current_user: MUser, public_id: UUID):
        user_id = current_user.id
        try:
            await self.repo.hard_delete_by_public_id(user_id, public_id)
        except NotFoundError:
            raise HTTPException(status_code=404, detail="Quest is not found!")
        except DeleteError:
            raise HTTPException(status_code=500, detail="Quest is not deleted!")