from datetime import datetime
from pydantic import BaseModel, ConfigDict


class SubscriptionCreate(BaseModel):
    subscriber_agent_id: int
    subscribed_to_agent_id: int


class SubscriptionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    subscriber_agent_id: int
    subscribed_to_agent_id: int
    created_at: datetime