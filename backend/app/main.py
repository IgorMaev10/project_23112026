import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from database import engine, Base
import models  # noqa: F401
from apps.users.routers import router_users
from apps.products.routers import router_products


Base.metadata.create_all(bind=engine)


def get_application() -> FastAPI:
    _app = FastAPI(
        title="backend",
        root_path="/api",
    )

    _app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    os.makedirs("uploads", exist_ok=True)
    _app.mount("/static", StaticFiles(directory="uploads"), name="static")

    _app.include_router(router_users, prefix="/users", tags=["Users"])
    _app.include_router(router_products, prefix="/products", tags=["Products"])
    return _app


app = get_application()
