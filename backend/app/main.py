import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.errors import register_error_handlers
from app.routers import (
    admin,
    admin_read,
    admin_tools,
    admin_users,
    auth,
    contests,
    health,
    practice,
    roadmap,
    runs,
    users,
)

API_PREFIX = "/api"


def create_app() -> FastAPI:
    settings = get_settings()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")

    app = FastAPI(title="Online Judge API", version="0.1.0")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
        allow_headers=["Authorization", "Content-Type"],
    )
    register_error_handlers(app)
    routers = (
        health.router,
        auth.router,
        contests.router,
        practice.router,
        roadmap.router,
        runs.router,
        users.router,
        admin.router,
        admin_read.router,
        admin_users.router,
        admin_tools.router,
    )
    for router in routers:
        app.include_router(router, prefix=API_PREFIX)
    return app


app = create_app()
