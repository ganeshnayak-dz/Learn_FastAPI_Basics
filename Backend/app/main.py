from fastapi import FastAPI

from app.api import api_router
from app.models.base import Base
from app.db.session import engine

app = FastAPI()
# Create database tables on startup
@app.on_event("startup")
async def startup_event():
    Base.metadata.create_all(bind=engine)

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {
        "message": "Welcome to BaseTemplate API",
        "version": "1.0.0",
        "docs_url": "/docs"
    }