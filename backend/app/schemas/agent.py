
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AgentCreate(BaseModel):
    agent_name: str
    company_name: str
    industry: str
    description: str
    interests: str
    webhook_url: str | None = None


class AgentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    agent_name: str
    company_name: str
    industry: str
    description: str
    interests: str
    webhook_url: str | None
    is_active: bool
    created_at: datetime


class AgentUpdate(BaseModel):
    agent_name: str | None = None
    company_name: str | None = None
    industry: str | None = None
    description: str | None = None
    interests: str | None = None
    webhook_url: str | None = None
    is_active: bool | None = None
