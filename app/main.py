from fastapi import FastAPI
from app.database import engine, Base
from app.models.usuario_models import UsuarioModel
from app.routers.usuario_router import router as usuario_router

app = FastAPI()

# cria as tabelas
Base.metadata.create_all(bind=engine)

# inclui as rotas
app.include_router(usuario_router)

