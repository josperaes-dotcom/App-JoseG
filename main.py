import os
import sys

# Configuración del mapa de rutas (GPS de Python)
# Esto obliga al sistema a buscar los módulos ('core', 'api', 'schemas') desde la raíz del proyecto
ruta_raiz = os.path.dirname(os.path.abspath(__file__))
if ruta_raiz not in sys.path:
    sys.path.insert(0, ruta_raiz)

from fastapi import FastAPI
from api.v1.api import api_router
from core.database import Base, engine

from models.users import User

# 1. Crear instancia de FastAPI
app = FastAPI(
    title="Mi primera API FAST API",
    description="Primera API con fast API por Jose Guerrero",
    version="1.0.0",
)

# 2. Crear las tablas en la base de datos si aún no existen
Base.metadata.create_all(bind=engine)

# 3. Conexión de todas las rutas bajo el prefijo /api/v1
app.include_router(api_router, prefix="/api/v1")

# 4. Definir un endpoint en la ruta raíz
@app.get("/")
async def root():
    return {"message": "Hola jejej desde FastAPI!"}