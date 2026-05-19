from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.exceptions import HTTPException as StarletteHTTPException
from fastapi.exceptions import RequestValidationError

from app.middleware.logging import logging_middleware
from app.middleware.exception_handler import (
    http_exception_handler,
    validation_exception_handler,
    generic_exception_handler,
)
from app.routers.auth_router import router as auth_router
from app.routers.admin_router import router as admin_router
from app.routers.manager_router import router as manager_router
from app.routers.employee_router import router as employee_router

app = FastAPI(
    title="Enterprise Leave Management System (ELMS)",
    version="1.0.0",
    description="A role-based leave management backend using FastAPI and MongoDB",
)

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
app.add_middleware(BaseHTTPMiddleware, dispatch=logging_middleware)

app.add_exception_handler(StarletteHTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, generic_exception_handler)

app.include_router(auth_router, prefix="/api")
app.include_router(admin_router, prefix="/api")
app.include_router(manager_router, prefix="/api")
app.include_router(employee_router, prefix="/api")


@app.get("/")
def root():
    return {"message": "ELMS API is running"}
