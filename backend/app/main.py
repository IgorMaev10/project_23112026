from fastapi import FastAPI
from apps.users.routers import router_users
from apps.products.routers import router_products


def get_application() -> FastAPI:
    _app = FastAPI(
        title='backend',
        root_path='/api',
    )
    _app.include_router(router_users, prefix='/users', tags=['Users'])
    _app.include_router(router_products, prefix='/products', tags=['Products'])
    return _app

app = get_application()
