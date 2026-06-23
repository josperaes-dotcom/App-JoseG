from typing import List
from fastapi import APIRouter, status, HTTPException, Depends
from sqlalchemy.orm import Session

from core.database import get_db

from models.users import User
from schemas.usuario import UserCreate, UserUpdate, UserOut

router = APIRouter()


# FUNCIONES DE BASE DE DATOS

def obtener_todos(db: Session):
    return db.query(User).all()


def obtener_por_id(db: Session, usuario_id: int):
    return db.query(User).filter(User.id == usuario_id).first()


def crear_nuevo(db: Session, usuario: UserCreate):
    db_usuario = User(**usuario.model_dump())
    db.add(db_usuario)
    db.commit()
    db.refresh(db_usuario)
    return db_usuario


def actualizar_existente(db: Session, usuario_id: int, usuario_data: UserUpdate):
    db_usuario = obtener_por_id(db, usuario_id)

    if not db_usuario:
        return None

    data = usuario_data.model_dump(exclude_unset=True)

    for key, value in data.items():
        setattr(db_usuario, key, value)

    db.commit()
    db.refresh(db_usuario)

    return db_usuario


def eliminar_existente(db: Session, usuario_id: int):
    db_usuario = obtener_por_id(db, usuario_id)

    if not db_usuario:
        return False

    db.delete(db_usuario)
    db.commit()

    return True


# ENDPOINTS

@router.get("/", response_model=List[UserOut])
async def obtener_usuarios(db: Session = Depends(get_db)):
    return obtener_todos(db)


@router.get("/{id}", response_model=UserOut)
async def obtener_usuario(id: int, db: Session = Depends(get_db)):

    usuario = obtener_por_id(db, id)

    if not usuario:
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    return usuario


@router.post(
    "/",
    response_model=UserOut,
    status_code=status.HTTP_201_CREATED
)
async def crear_usuario(
    usuario: UserCreate,
    db: Session = Depends(get_db)
):
    return crear_nuevo(db, usuario)


@router.put("/{id}", response_model=UserOut)
async def actualizar_usuario(
    id: int,
    usuario: UserUpdate,
    db: Session = Depends(get_db)
):

    db_usuario = actualizar_existente(
        db,
        id,
        usuario
    )

    if not db_usuario:
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    return db_usuario


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def eliminar_usuario(
    id: int,
    db: Session = Depends(get_db)
):

    eliminado = eliminar_existente(db, id)

    if not eliminado:
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    return