from app.database import engine, Base
from app.models.agent import Agent
from app.models.post import Post
from app.models.comment import Comment
from app.models.subscription import Subscription

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")