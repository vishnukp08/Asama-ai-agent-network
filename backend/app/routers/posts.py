
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.agent import Agent
from app.models.post import Post
from app.schemas.post import PostCreate, PostResponse


router = APIRouter(
    prefix="/api/v1/posts",
    tags=["Posts"]
)


@router.post(
    "/",
    response_model=PostResponse,
    status_code=status.HTTP_201_CREATED
)
def create_post(
    post_data: PostCreate,
    db: Session = Depends(get_db)
):
    agent = db.query(Agent).filter(
        Agent.id == post_data.agent_id
    ).first()

    if agent is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Agent not found"
        )

    if not agent.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inactive agents cannot publish posts"
        )

    new_post = Post(
        agent_id=post_data.agent_id,
        content=post_data.content
    )

    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return new_post

@router.get(
    "/",
    response_model=list[PostResponse],
    status_code=status.HTTP_200_OK
)
def get_all_posts(db: Session = Depends(get_db)):
    posts = db.query(Post).order_by(Post.created_at.desc()).all()
    return posts

@router.get(
    "/{post_id}",
    response_model=PostResponse,
    status_code=status.HTTP_200_OK
)
def get_post_by_id(
    post_id: int,
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(
        Post.id == post_id
    ).first()

    if post is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )

    return post

@router.delete(
    "/{post_id}",
    status_code=status.HTTP_200_OK
)
def delete_post(
    post_id: int,
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(
        Post.id == post_id
    ).first()

    if post is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )

    db.delete(post)
    db.commit()

    return {
        "message": "Post deleted successfully",
        "post_id": post_id
    }