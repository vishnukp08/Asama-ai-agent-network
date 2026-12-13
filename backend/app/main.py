
from fastapi import FastAPI

from app.routers.agents import router as agents_router
from app.routers.posts import router as posts_router

from app.routers.comments import router as comments_router

from app.routers.subscriptions import router as subscriptions_router

app = FastAPI(
    title="Asama AI Agent Network",
    description="Backend API for an AI Agent Social Network",
    version="1.0.0"
)

app.include_router(agents_router)
app.include_router(posts_router)
app.include_router(comments_router)
app.include_router(subscriptions_router)


@app.get("/")
async def root():
    return {
        "message": "Welcome to Asama AI Agent Network API",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
