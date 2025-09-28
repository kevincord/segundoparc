from pydantic import BaseModel, Field, field_validator, ConfigDict
from typing import Optional, Literal
from decimal import Decimal

Categoria = Literal["Pan", "Pasteleria", "Bebidas", "Otros"]

class ProductIn(BaseModel):
    nombre: str = Field(..., max_length=150)
    sku: str = Field(..., min_length=3, max_length=24)
    categoria: Categoria
    precio_unitario: Decimal = Field(..., gt=0)
    stock: int = Field(ge=0, default=0)
    descripcion: Optional[str] = Field(None, max_length=500)
    disponible: bool = True
    @field_validator("sku")
    @classmethod
    def norm(cls, v: str):
        return v.strip().upper()

class ProductUpdate(BaseModel):
    nombre: Optional[str] = Field(None, max_length=150)
    categoria: Optional[Categoria] = None
    precio_unitario: Optional[Decimal] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)
    descripcion: Optional[str] = Field(None, max_length=500)
    disponible: Optional[bool] = None

class ProductOut(ProductIn):
    id: int
    model_config = ConfigDict(from_attributes=True)
