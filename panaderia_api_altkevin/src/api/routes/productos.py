from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.db.session import get_db
from src.schemas.producto import ProductIn, ProductOut, ProductUpdate
from src.services import producto_service as service

router = APIRouter(prefix="/api/v1/productos", tags=["productos"])

@router.post("/", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
def crear(payload: ProductIn, db: Session = Depends(get_db)):
    return service.crear(db, payload)

@router.get("/", response_model=list[ProductOut])
def listar(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return service.listar(db, skip, limit)

@router.get("/{id}", response_model=ProductOut)
def obtener(id: int, db: Session = Depends(get_db)):
    prod = service.obtener(db, id)
    if not prod:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return prod

@router.put("/{id}", response_model=ProductOut)
def actualizar(id: int, payload: ProductUpdate, db: Session = Depends(get_db)):
    return service.actualizar(db, id, payload)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(id: int, db: Session = Depends(get_db)):
    service.eliminar(db, id)
    return None
