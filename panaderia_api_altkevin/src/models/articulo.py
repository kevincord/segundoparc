from sqlalchemy import Column, Integer, String, Numeric, Boolean, DateTime, func, CheckConstraint, UniqueConstraint
from src.db.session import Base

class Articulo(Base):
    __tablename__ = "articulos"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(150), nullable=False, index=True)
    sku = Column(String(24), nullable=False, unique=True, index=True)
    categoria = Column(String(20), nullable=False)
    precio_unitario = Column(Numeric(10,2), nullable=False)
    stock = Column(Integer, nullable=False, default=0)
    descripcion = Column(String(500), nullable=True)
    disponible = Column(Boolean, nullable=False, default=True)
    fecha_registro = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    fecha_actualizacion = Column(DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now())
    __table_args__ = (
        UniqueConstraint("sku", name="uq_articulo_sku"),
        CheckConstraint("precio_unitario > 0", name="ck_articulo_precio_pos"),
        CheckConstraint("stock >= 0", name="ck_articulo_stock_nonneg"),
    )
