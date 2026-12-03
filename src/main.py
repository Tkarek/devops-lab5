from fastapi import FastAPI

from src.routers.user import router


def create_app():
    app = FastAPI(title="Lab 5. Users API")
    app.state.users = {1: {"id": 1, "name": "Anna"}}
    app.include_router(router)
    return app


app = create_app()
