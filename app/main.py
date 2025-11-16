from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.config import settings


def create_app() -> FastAPI:
    
    app = FastAPI(
        title="November7 QA Service",
        version="0.1.0",
        description="Question-answering service over November7 messages.",
    )

    app.include_router(api_router, prefix=settings.API_V1_PREFIX)
    return app


app = create_app()
