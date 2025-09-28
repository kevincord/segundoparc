from sqlalchemy.orm import Session
from src.repositories.producto_repo import ProductoRepository
from src.schemas.producto import ProductIn, ProductUpdate

def repo(db: Session) -> ProductoRepository:
    return ProductoRepository(db)

def crear(db: Session, data: ProductIn):
    return repo(db).create(data)

def listar(db: Session, skip: int, limit: int):
    return repo(db).list(skip, limit)

def obtener(db: Session, id: int):
    return repo(db).get(id)

def actualizar(db: Session, id: int, data: ProductUpdate):
    return repo(db).update(id, data)

def eliminar(db: Session, id: int):
    repo(db).delete(id)
    return None
