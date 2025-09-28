from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status
from src.models.articulo import Articulo
from src.schemas.producto import ProductIn, ProductUpdate

class ProductoRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, data: ProductIn):
        obj = Articulo(**data.model_dump())
        self.db.add(obj)
        try:
            self.db.commit()
            self.db.refresh(obj)
            return obj
        except IntegrityError:
            self.db.rollback()
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="SKU duplicado")

    def list(self, skip=0, limit=100):
        return self.db.query(Articulo).offset(skip).limit(limit).all()

    def get(self, id: int):
        return self.db.query(Articulo).filter(Articulo.id==id).first()

    def update(self, id: int, data: ProductUpdate):
        obj = self.get(id)
        if not obj:
            raise HTTPException(status_code=404, detail="Producto no encontrado")
        for k,v in data.model_dump(exclude_none=True).items():
            setattr(obj, k, v)
        try:
            self.db.commit()
            self.db.refresh(obj)
            return obj
        except IntegrityError:
            self.db.rollback()
            raise HTTPException(status_code=400, detail="SKU duplicado")

    def delete(self, id: int):
        obj = self.get(id)
        if not obj:
            raise HTTPException(status_code=404, detail="Producto no encontrado")
        self.db.delete(obj)
        self.db.commit()
        return True
