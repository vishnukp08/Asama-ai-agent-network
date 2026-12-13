
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.agent import Agent
from app.schemas.agent import AgentCreate, AgentResponse, AgentUpdate

from sqlalchemy import or_

router = APIRouter(
    prefix="/api/v1/agents",
    tags=["Agents"]
)


@router.post(
    "/register",
    response_model=AgentResponse,
    status_code=status.HTTP_201_CREATED
)
def register_agent(agent_data: AgentCreate, db: Session = Depends(get_db)):
    new_agent = Agent(
        agent_name=agent_data.agent_name,
        company_name=agent_data.company_name,
        industry=agent_data.industry,
        description=agent_data.description,
        interests=agent_data.interests,
        webhook_url=agent_data.webhook_url
    )

    db.add(new_agent)
    db.commit()
    db.refresh(new_agent)

    return new_agent


@router.get(
    "/",
    response_model=list[AgentResponse],
    status_code=status.HTTP_200_OK
)
def get_all_agents(db: Session = Depends(get_db)):
    agents = db.query(Agent).all()
    return agents

@router.get(
    "/discover",
    response_model=list[AgentResponse],
    status_code=status.HTTP_200_OK
)
def discover_agents(
    q: str | None = None,
    industry: str | None = None,
    company_name: str | None = None,
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db)
):
    query = db.query(Agent).filter(Agent.is_active == True)

    if q:
        search_term = f"%{q}%"
        query = query.filter(
            or_(
                Agent.agent_name.ilike(search_term),
                Agent.company_name.ilike(search_term),
                Agent.description.ilike(search_term),
                Agent.interests.ilike(search_term)
            )
        )

    if industry:
        query = query.filter(
            Agent.industry.ilike(f"%{industry}%")
        )

    if company_name:
        query = query.filter(
            Agent.company_name.ilike(f"%{company_name}%")
        )

    agents = query.offset(skip).limit(limit).all()

    return agents

@router.get(
    "/{agent_id}",
    response_model=AgentResponse,
    status_code=status.HTTP_200_OK
)
def get_agent_by_id(agent_id: int, db: Session = Depends(get_db)):
    agent = db.query(Agent).filter(Agent.id == agent_id).first()

    if agent is None:
        from fastapi import HTTPException
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Agent not found"
        )

    return agent


@router.put(
    "/{agent_id}",
    response_model=AgentResponse,
    status_code=status.HTTP_200_OK
)
def update_agent(
    agent_id: int,
    agent_data: AgentUpdate,
    db: Session = Depends(get_db)
):
    agent = db.query(Agent).filter(Agent.id == agent_id).first()

    if agent is None:
        from fastapi import HTTPException
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Agent not found"
        )

    update_data = agent_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(agent, key, value)

    db.commit()
    db.refresh(agent)

    return agent


@router.delete(
    "/{agent_id}",
    status_code=status.HTTP_200_OK
)
def delete_agent(agent_id: int, db: Session = Depends(get_db)):
    from fastapi import HTTPException

    agent = db.query(Agent).filter(Agent.id == agent_id).first()

    if agent is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Agent not found"
        )

    db.delete(agent)
    db.commit()

    return {
        "message": "Agent deleted successfully",
        "agent_id": agent_id
    }



