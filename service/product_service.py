import sys
import os
# Con estas líneas aseguramos que el archivo reconozca la raíz del proyecto
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.orm import Session
from core.models.products import Product
from schemas.producto import ProductCreate, ProductUpdate
# 1. CREAR (Create)
def crear_producto(db: Session, producto: ProductCreate):
    nuevo_producto = Product(
        nombre=producto.nombre,
        stock=producto.stock,
        precio=producto.precio
    )
    db.add(nuevo_producto)
    db.commit()
    db.refresh(nuevo_producto)
    return nuevo_producto

# 2. LEER TODOS LOS PRODUCTOS (Read)
def obtener_productos(db: Session):
    return db.query(Product).all()

# 3. LEER UN PRODUCTO POR ID (Read)
def obtener_producto_por_id(db: Session, producto_id: int):
    return db.query(Product).filter(Product.id == producto_id).first()

# 4. ACTUALIZAR (Update)
def actualizar_producto(db: Session, producto_id: int, producto_actualizado: ProductUpdate):
    db_producto = db.query(Product).filter(Product.id == producto_id).first()
    if db_producto:
        # Solo actualiza los campos que el usuario envió
        data_actualizada = producto_actualizado.dict(exclude_unset=True)
        for llave, valor in data_actualizada.items():
            setattr(db_producto, llave, valor)
        
        db.commit()
        db.refresh(db_producto)
    return db_producto

# 5. ELIMINAR (Delete)
def eliminar_producto(db: Session, producto_id: int):
    db_producto = db.query(Product).filter(Product.id == producto_id).first()
    if db_producto:
        db.delete(db_producto)
        db.commit()
        return True
    return False