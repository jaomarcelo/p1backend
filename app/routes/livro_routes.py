from fastapi import APIRouter
from app.schemas.livro_schema import Livro
from app.services import livro_service

router = APIRouter()

@router.post("/livros")
def criar(livro: Livro):
    return livro_service.criar_livro(livro)

@router.get("/livros")
def listar():
    return livro_service.listar_livros()

@router.get("/livros/{id}")
def buscar(id: str):
    return livro_service.buscar_livro(id)

@router.put("/livros/{id}")
def atualizar(id: str, livro: Livro):
    return livro_service.atualizar_livro(id, livro)

@router.delete("/livros/{id}")
def deletar(id: str):
    return livro_service.deletar_livro(id)