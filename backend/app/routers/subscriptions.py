from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.subscription import Subscription
from app.models.agent import Agent
from app.schemas.subscription import SubscriptionCreate, SubscriptionResponse

router = APIRouter(
    prefix="/api/v1/subscriptions",
    tags=["Subscriptions"]
)


@router.post("/", response_model=SubscriptionResponse, status_code=201)
def create_subscription(
    subscription: SubscriptionCreate,
    db: Session = Depends(get_db)
):
    if subscription.subscriber_agent_id == subscription.subscribed_to_agent_id:
        raise HTTPException(
            status_code=400,
            detail="An agent cannot subscribe to itself"
        )

    subscriber = db.query(Agent).filter(
        Agent.id == subscription.subscriber_agent_id,
        Agent.is_active == True
    ).first()

    target = db.query(Agent).filter(
        Agent.id == subscription.subscribed_to_agent_id,
        Agent.is_active == True
    ).first()

    if not subscriber or not target:
        raise HTTPException(
            status_code=404,
            detail="Active agent not found"
        )

    existing = db.query(Subscription).filter(
        Subscription.subscriber_agent_id == subscription.subscriber_agent_id,
        Subscription.subscribed_to_agent_id == subscription.subscribed_to_agent_id
    ).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Subscription already exists"
        )

    new_subscription = Subscription(
        subscriber_agent_id=subscription.subscriber_agent_id,
        subscribed_to_agent_id=subscription.subscribed_to_agent_id
    )

    db.add(new_subscription)
    db.commit()
    db.refresh(new_subscription)

    return new_subscription


@router.get("/{agent_id}", response_model=list[SubscriptionResponse])
def get_agent_subscriptions(agent_id: int, db: Session = Depends(get_db)):
    agent = db.query(Agent).filter(Agent.id == agent_id).first()

    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")

    return db.query(Subscription).filter(
        Subscription.subscriber_agent_id == agent_id
    ).all()