from flask import Flask, request

app = Flask(__name__)

"""VARIÁVEIS"""

chamados = []
proximo_id = 1

"""
ROTAS DA APLICAÇÃO
"""

@app.get("/")
def inicio():
    """ Rota inicial da aplicação"""
    return {
        "mensagem": "API de chamados em funcionamento"
    }

@app.post("/chamados")
def create_chamado():
    """Cadastra um novo chamado"""
    
    global proximo_id

    chamado =  request.get_json()
    chamado ["id"] = proximo_id
    chamado ["status"] = "aberto"

    chamados.append(chamado)
    proximo_id +=1

    return chamado, 201

@app.get("/chamados")
def get_chamados():
    """Retorna todos os chamados cadastrados"""

    return chamados, 200


@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    """Retorna o chamado que tem id == chamado_id"""
    
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return{"mensagem": "Chamado não encontrado"}, 404
