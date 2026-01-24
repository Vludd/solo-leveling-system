from fastapi import APIRouter, Depends, HTTPException, Response
from fastapi.security import OAuth2PasswordRequestForm

from app.schemas.auth import Register as SRegister
from app.services.auth import AuthService


router = APIRouter()

@router.post("/login")
async def login(
    data: OAuth2PasswordRequestForm = Depends(),
    service: AuthService = Depends()
):
    response = await service.login(data)
    return response


@router.post("/register")
async def register(
    data: SRegister,
    service: AuthService = Depends()
):
    registered = await service.register(data)
    
    if not registered:
        return HTTPException(status_code=400, detail="Unknown error while registration")
    
    return Response(status_code=201)
