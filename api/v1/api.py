from fastapi import APIRouter
from api.v1.endpoints import products
from api.v1.endpoints import users

api_router = APIRouter()

api_router.include_router(
    products.router,
    prefix="/productos",
    tags=["Productos"]
)

api_router.include_router(
    users.router,
    prefix="/usuarios",
    tags=["Usuarios"]
)