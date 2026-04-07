from app.database import collection
from bson import ObjectId

def livro_helper(livro):
    return {
        "id": str(livro["_id"]),
        "titulo": livro["titulo"],
        "autor": livro["autor"],
        "ano": livro["ano"],
        "genero": livro["genero"]
    }

def criar_livro(data):
    return collection.insert_one(data)

def listar_livros():
    return [livro_helper(l) for l in collection.find()]

def buscar_livro(id):
    return collection.find_one({"_id": ObjectId(id)})

def atualizar_livro(id, data):
    return collection.update_one({"_id": ObjectId(id)}, {"$set": data})

def deletar_livro(id):
    return collection.delete_one({"_id": ObjectId(id)})