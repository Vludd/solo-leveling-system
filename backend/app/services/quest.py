from uuid import UUID
from fastapi import HTTPException
from app.dependencies.repositories import QuestRepositoryDep
from app.schemas.quest import QuestCreate as SQuestCreate

from app.models import User as MUser


class QuestService:
    def __init__(self, repo: QuestRepositoryDep):
        self.repo = repo

    async def read_by_public_id(self, current_user: MUser, public_id: UUID):
        user_id = current_user.id
        
        quest = await self.repo.read_by_public_id(public_id)
        
        if not quest:
            raise HTTPException(status_code=404, detail="Quest is not found!")
            
        if quest.user_id != user_id:
            raise HTTPException(status_code=403, detail="The user does not have access to this quest!")
            
        return quest

    async def read_all(self, current_user: MUser, reverse: bool = False):
        user_id = current_user.id
        
        quests = await self.repo.read_all_by_user_id(user_id, reverse)
        return quests
    
    async def create(self, current_user: MUser, data: SQuestCreate):
        user_id = current_user.id
        
        quest_data = data.model_dump()
        quest_data["user_id"] = user_id
        
        created_quest = await self.repo.create(quest_data)
        if not created_quest:
            raise HTTPException(status_code=500, detail="Quest is not created!")
        
        return created_quest
