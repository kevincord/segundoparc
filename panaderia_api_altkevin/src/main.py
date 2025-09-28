from fastapi import FastAPI
from src.db.session import Base, engine
from src.api.routes.productos import router as productos_router
from src.core.config import settings

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name, version=settings.app_version)
app.include_router(productos_router)

@app.get("/", tags=["health"])
def health():
    return {"status": "ok", "service": settings.app_name}
