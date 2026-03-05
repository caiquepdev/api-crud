from fastapi import APIRouter, HTTPException
from app.schemas.usuario_schema import UsuarioCreate
from app.services import usuario_service

router = APIRouter(prefix="/usuarios", tags=["Usuários"])


@router.get("/")
def listar():
    usuarios = usuario_service.listar()
    return [dict(usuario) for usuario in usuarios]


@router.get("/{id}")
def buscar(id: int):
    usuario = usuario_service.buscar(id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    return dict(usuario)


@router.post("/")
def criar(usuario: UsuarioCreate):
    novo_id = usuario_service.criar(usuario.nome, usuario.email)
    return {"id": novo_id, "nome": usuario.nome, "email": usuario.email}


@router.put("/{id}")
def atualizar(id: int, usuario: UsuarioCreate):
    atualizado = usuario_service.atualizar(id, usuario.nome, usuario.email)
    if not atualizado:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    return {"mensagem": "Usuário atualizado com sucesso"}


@router.delete("/{id}")
def deletar(id: int):
    deletado = usuario_service.deletar(id)
    if not deletado:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    return {"mensagem": "Usuário removido com sucesso"}