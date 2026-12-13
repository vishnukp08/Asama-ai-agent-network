from sqlalchemy import Column, Integer, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.sql import func
from app.database import Base


class Subscription(Base):
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True, index=True)
    subscriber_agent_id = Column(
        Integer, ForeignKey("agents.id"), nullable=False
    )
    subscribed_to_agent_id = Column(
        Integer, ForeignKey("agents.id"), nullable=False
    )
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (
        UniqueConstraint(
            "subscriber_agent_id",
            "subscribed_to_agent_id",
            name="unique_agent_subscription"
        ),
    )