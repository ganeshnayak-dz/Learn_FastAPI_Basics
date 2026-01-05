from fastapi import APIRouter
from app.api.v1.endpoints import blog

api_router = APIRouter()
api_router.include_router(blog.router, prefix="/blogs", tags=["blogs"])