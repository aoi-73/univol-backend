from fastapi import FastAPI
from app.database import engine, Base
from app.routers import auth, users, organizations, events, postulations

# Crear tablas (solo en dev; en prod usar Alembic)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Voluntariado Huancayo API")

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(organizations.router)
app.include_router(events.router)
app.include_router(postulations.router)

@app.get("/")
def root():
    return {"message": "API Voluntariado Huancayo - backend activo"}
