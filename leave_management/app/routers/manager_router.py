from fastapi import APIRouter
from app.controllers import manager_controller

router = APIRouter(prefix="/manager", tags=["Manager"])
router.include_router(manager_controller.router)
