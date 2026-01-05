from sqlalchemy.orm import Session
from app.models.blog import Blog
from app.schemas.blog import BlogCreate, BlogUpdate
from datetime import datetime
from typing import List, Optional

def get_blog(db: Session, blog_id: int) -> Optional[Blog]:
    return db.query(Blog).filter(Blog.id == blog_id).first()


def get_blogs(db: Session, skip: int = 0, limit: int = 100) -> List[Blog]:
    return db.query(Blog).offset(skip).limit(limit).all()

def create_blog(db: Session, blog: BlogCreate) -> Blog:
    db_blog = Blog(title=blog.title,
     content=blog.content,
     created_at=datetime.now(),
     updated_at=datetime.now()
     )
    db.add(db_blog)
    db.commit()
    db.refresh(db_blog)
    return db_blog

def update_blog(db: Session, blog_id: int, blog: BlogUpdate) -> Optional[Blog]:
    db_blog = db.query(Blog).filter(Blog.id == blog_id).first()
    if not db_blog:
        return None
    update_data = blog.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_blog, key, value)
    
    db_blog.updated_at = datetime.now()
    db.commit()
    db.refresh(db_blog)
    return db_blog


def delete_blog(db: Session, blog_id: int) -> bool:
    """Delete a blog"""
    db_blog = db.query(Blog).filter(Blog.id == blog_id).first()
    if not db_blog:
        return False
    
    db.delete(db_blog)
    db.commit()
    return True