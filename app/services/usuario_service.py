from app.repositories import usuario_repository

def listar():
    return usuario_repository.listar_usuarios()


def buscar(id: int):
    return usuario_repository.buscar_usuario(id)


def criar(nome: str, email: str):
    return usuario_repository.criar_usuario(nome, email)


def atualizar(id: int, nome: str, email: str):
    usuario = usuario_repository.buscar_usuario(id)
    if not usuario:
        return None

    usuario_repository.atualizar_usuario(id, nome, email)
    return True


def deletar(id: int):
    usuario = usuario_repository.buscar_usuario(id)
    if not usuario:
        return None

    usuario_repository.deletar_usuario(id)
    return True