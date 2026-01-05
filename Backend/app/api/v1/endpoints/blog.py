from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.schemas.blog import BlogCreate, BlogUpdate, BlogResponse
from app.services import blog_service

router = APIRouter()

@router.get("/", response_model=List[BlogResponse])
async def get_blogs(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all blogs"""
    blogs = blog_service.get_blogs(db, skip=skip, limit=limit)
    return blogs

@router.get("/{blog_id}", response_model=BlogResponse)
async def get_blog(blog_id: int, db: Session = Depends(get_db)):
    """Get a single blog by ID"""
    blog = blog_service.get_blog(db, blog_id=blog_id)
    if blog is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Blog not found"
        )
    return blog

@router.post("/", response_model=BlogResponse, status_code=status.HTTP_201_CREATED)
async def create_blog(blog: BlogCreate, db: Session = Depends(get_db)):
    """Create a new blog"""
    return blog_service.create_blog(db=db, blog=blog)

@router.put("/{blog_id}", response_model=BlogResponse)
async def update_blog(
    blog_id: int,
    blog: BlogUpdate,
    db: Session = Depends(get_db)
):
    """Update an existing blog"""
    db_blog = blog_service.update_blog(db, blog_id=blog_id, blog=blog)
    if db_blog is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Blog not found"
        )
    return db_blog

@router.delete("/{blog_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_blog(blog_id: int, db: Session = Depends(get_db)):
    """Delete a blog"""
    success = blog_service.delete_blog(db, blog_id=blog_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Blog not found"
        )
    return None