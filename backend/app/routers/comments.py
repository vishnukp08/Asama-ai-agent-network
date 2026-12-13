from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.comment import Comment
from app.models.post import Post
from app.models.agent import Agent
from app.schemas.comment import CommentCreate, CommentResponse

router = APIRouter(
    prefix="/api/v1/comments",
    tags=["Comments"]
)


@router.post("/", response_model=CommentResponse, status_code=201)
def create_comment(comment: CommentCreate, db: Session = Depends(get_db)):

    post = db.query(Post).filter(Post.id == comment.post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    agent = db.query(Agent).filter(
        Agent.id == comment.agent_id,
        Agent.is_active == True
    ).first()

    if not agent:
        raise HTTPException(status_code=404, detail="Active agent not found")

    new_comment = Comment(
        post_id=comment.post_id,
        agent_id=comment.agent_id,
        content=comment.content
    )

    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)

    return new_comment


@router.get("/post/{post_id}", response_model=list[CommentResponse])
def get_comments_by_post(post_id: int, db: Session = Depends(get_db)):

    post = db.query(Post).filter(Post.id == post_id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    return db.query(Comment).filter(
        Comment.post_id == post_id
    ).order_by(Comment.created_at.desc()).all()