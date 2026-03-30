from fastapi import FastAPI
from src.interfaces.routes import router


def create_app() -> FastAPI:
    app = FastAPI(
        title="AI Trading Assistant",
        version="0.1.0",
        description="AI-powered trading analysis platform"
    )

    app.include_router(router)

    return app


app = create_app()