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
    
    global proximo_id

    chamado =  request.get_json()
    chamado ["id"] = proximo_id
    chamados.append(chamado)
    proximo_id +=1

    return {
        "mensage": "Chamado criado",
        "chamado": chamado
    }, 200

@app.get("/chamados")
def get_chamados():
    global chamados
    return chamados

@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    """Retorna o chamado que tem id == chamado_id"""
    return{
        "id": chamado_id,
        "titulo": "Impressora com problema",
        "status": "aberto"
    }
