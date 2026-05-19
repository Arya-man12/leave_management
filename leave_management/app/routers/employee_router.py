from fastapi import APIRouter
from app.controllers import employee_controller

router = APIRouter(prefix="/employee", tags=["Employee"])
router.include_router(employee_controller.router)
