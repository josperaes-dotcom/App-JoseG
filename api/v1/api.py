from fastapi import APIRouter
from api.v1.endpoints import products

# Si tienes la importación de users combinada, sepárala y coméntala así:
# from api.v1.endpoints import users 

api_router = APIRouter()

# Conectamos el enrutador de productos
api_router.include_router(products.router, prefix="/productos", tags=["Productos"])

# Comentamos temporalmente la de usuarios hasta que crees el archivo users.py
# api_router.include_router(users.router, prefix="/usuarios", tags=["Usuarios"])
