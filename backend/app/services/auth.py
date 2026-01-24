from fastapi import HTTPException
from fastapi.security import OAuth2PasswordRequestForm

from app.dependencies.repositories import UserRepositoryDep, ProfileRepositoryDep
from app.models.user import User as MUser

from app.schemas.auth import Register as SRegister
from app.utils.encryption import get_password_hash, verify_password
from app.utils.jwt import create_access_token


class AuthService:
    def __init__(
        self, 
        user_repo: UserRepositoryDep,
        profile_repo: ProfileRepositoryDep,
    ):
        self.user_repo = user_repo
        self.profile_repo = profile_repo

    async def login(self, data: OAuth2PasswordRequestForm):
        exists_user = await self.user_repo.read_by_username(data.username)
        
        if not exists_user or not verify_password(data.password, exists_user.password_hash):
            raise HTTPException(status_code=403, detail="Invalid credentials!")
        
        access_token = create_access_token({"sub": str(exists_user.public_id)})
        return { "access_token": access_token, "token_type": "bearer" }
    
    async def register(self, data: SRegister) -> bool:
        exists_user = await self.user_repo.read_by_username(data.username)
        
        if exists_user:
            raise HTTPException(status_code=409, detail="User with this username already exists!")
        
        if data.password != data.password_verify:
            raise HTTPException(status_code=400, detail="Passwords do not match!")
        
        hashed_password = get_password_hash(data.password)
        
        user_data = data.model_dump(exclude={"password", "password_verify"})
        user_data["password_hash"] = hashed_password
        
        created_user: MUser = await self.user_repo.create_with_profile(user_data)
        if not created_user:
            raise HTTPException(status_code=500, detail="User is not created!")

        return True
