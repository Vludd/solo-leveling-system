from fastapi import APIRouter
from app.routes.v1.auth import router as auth_router
from app.routes.v1.users import router as users_router


router_v1 = APIRouter()
router_v1.include_router(auth_router, prefix="/auth", tags=["Auth"])
router_v1.include_router(users_router, prefix="/users", tags=["Users"])
