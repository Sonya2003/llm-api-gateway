from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.api.routes_auth import router as routes_auth
from app.api.routes_chat import router as routes_chat
from app.db.session import engine
from app.db.base import Base

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

def create_app() -> FastAPI:
    app = FastAPI(
        title="LLM API Gateway",
        description="Защищённое API для работы с большой языковой моделью",
        version="1.0.0",
        lifespan=lifespan
    )
    app.include_router(routes_auth)
    app.include_router(routes_chat)

    @app.get("/health")
    async def health_check():
        return {"status": "ok"}
    return app

app = create_app()
