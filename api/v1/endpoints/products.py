from typing import List
from fastapi import APIRouter, status, HTTPException, Depends
from sqlalchemy.orm import Session

# Esta importación está bien porque get_db está dentro de core/database
from core.database import get_db 

# CORRECCIÓN: models y schemas están sueltos en la raíz, y el archivo es producto.py
from models.products import Product
from schemas.producto import ProductCreate, ProductUpdate, ProductOut

router = APIRouter()

# --- FUNCIONES DE BASE DE DATOS (SERVICIO INTEGRADO) ---

def obtener_todos(db: Session):
    return db.query(Product).all()

def obtener_por_id(db: Session, producto_id: int):
    return db.query(Product).filter(Product.id == producto_id).first()

def crear_nuevo(db: Session, producto: ProductCreate):
    db_producto = Product(**producto.model_dump())
    db.add(db_producto)
    db.commit()
    db.refresh(db_producto)
    return db_producto

def actualizar_existente(db: Session, producto_id: int, producto_data: ProductUpdate):
    db_producto = obtener_por_id(db, producto_id)
    if not db_producto:
        return None
    data = producto_data.model_dump(exclude_unset=True)
    for key, value in data.items():
        setattr(db_producto, key, value)
    db.commit()
    db.refresh(db_producto)
    return db_producto

def eliminar_existente(db: Session, producto_id: int):
    db_producto = obtener_por_id(db, producto_id)
    if not db_producto:
        return False
    db.delete(db_producto)
    db.commit()
    return True


# --- ENDPOINTS DE LA API ---

# 1. Consulta general
@router.get("/", response_model=List[ProductOut])
async def obtener_productos(db: Session = Depends(get_db)):
    """Retorna la lista completa de productos almacenados en la base de datos real."""
    return obtener_todos(db)
    
# 2. Consulta específica
@router.get("/{id}", response_model=ProductOut)
def obtener_producto(id: int, db: Session = Depends(get_db)):
    """Busca y retorna un producto específico según su ID desde la base de datos."""
    producto = obtener_por_id(db, id)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto    

# 3. Agregar un producto
@router.post("/", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
async def crear_producto(new_product: ProductCreate, db: Session = Depends(get_db)):
    """Crea un nuevo producto y lo guarda en la base de datos real."""
    return crear_nuevo(db, new_product)

# 4. Actualizar un producto
@router.put("/{id}", response_model=ProductOut)
async def actualizar_producto(id: int, producto: ProductUpdate, db: Session = Depends(get_db)):
    """Actualiza los campos de un producto existente identificado por su ID."""
    db_producto = actualizar_existente(db, id, producto)
    if not db_producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return db_producto

# 5. Eliminar un producto
@router.delete("/{producto_id}", status_code=status.HTTP_204_NO_CONTENT)
async def eliminar_producto(producto_id: int, db: Session = Depends(get_db)):
    """Elimina permanentemente un producto de la base de datos."""
    eliminado = eliminar_existente(db, producto_id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return