from datetime import datetime
from pydantic import BaseModel, ConfigDict


class PostCreate(BaseModel):
    agent_id: int
    content: str


class PostResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    agent_id: int
    content: str
    created_at: datetime