from sqlalchemy.orm import Session
from app.models.usuario_models import UsuarioModel


def listar(db: Session):
    return db.query(UsuarioModel).all()


def buscar_por_id(db: Session, usuario_id: int):
    return db.query(UsuarioModel).filter(
        UsuarioModel.id == usuario_id
    ).first()


def buscar_por_email(db: Session, email: str):
    return db.query(UsuarioModel).filter(
        UsuarioModel.email == email
    ).first()


def criar(db: Session, nome: str, email: str, senha_hash: str):
    novo_usuario = UsuarioModel(
        nome=nome,
        email=email,
        senha=senha_hash
    )

    db.add(novo_usuario)
    db.commit()
    db.refresh(novo_usuario)

    return novo_usuario


def deletar(db: Session, usuario: UsuarioModel):
    db.delete(usuario)
    db.commit()