from flask import Flask, request
from flasgger import Swagger

#Criando a aplicação Flask, ou seja, nossa API
app = Flask(__name__)

#Criando a documentação automática da API
swagger = Swagger (app, template={
    "swagger": "2.0",
    "info":{
        "title": "API de Chamados",
        "version": "0.1",
        "description": "Projeto da disciplina ADS0021",
    }
})

"""VARIÁVEIS"""

chamados = []
proximo_id = 1

"""
ROTAS DA APLICAÇÃO
"""

@app.get("/")
def inicio():
    """ Rota inicial da aplicação
    Esta rota verifica o funcionamento da API.
    ---
    tags:
      - Inicio
    produces:
      - application/json
    responses:
      200:
        description: API em funcionamento
    """
    return {
        "mensagem": "API de chamados em funcionamento"
    }

@app.post("/chamados")
def create_chamado():
    """Cadastrar chamado
    Esta rota cadastra os chamados na API.
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, prioridade]
          properties:
            titulo:
                type: string
                example: Impresora sem conexão
            descricao:
                type: string
                example: A impressora não está imprimindo
            solicitante:
                type: string
                example: Ana  
            prioridade:
                type: string
                example: media
    responses:
      201:
        description: Chamado cadastrado com sucesso
    """
    
    global proximo_id

    chamado =  request.get_json()
    chamado ["id"] = proximo_id
    chamado ["status"] = "aberto"

    chamados.append(chamado)
    proximo_id +=1

    return chamado, 201

@app.get("/chamados")
def read_chamados():
    """Listar chamados
    Esta rota retorna todos os chamados cadastrados.
    ---
    tags:
      - Chamados
    produces:
      - application/json
    responses:
      200:
        description: Lista de chamados cadastrados ou lista vazia
    """

    return chamados, 200


@app.get("/chamados/<int:chamado_id>")
def read_chamado(chamado_id):
    """Consultar chamado por ID
    Esta rota retorna o chamado correspondente ao identificador informado.
    ---
    tags:
      - Chamados
    produces:
      - application/json
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
    responses:
      200:
        description: Chamado encontrado com sucesso
      404:
        description: Chamado não encontrado
    """
    
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return{"mensagem": "Chamado não encontrado"}, 404

@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    """Atualizar chamado
    Esta rota atualiza os dados de um chamado existente, preservando seu ID.
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, status, prioridade]
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora está sendo reparada
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: em_andamento
            prioridade:
              type: string
              example: alta
    responses:
      200:
        description: Chamado atualizado com sucesso
      404:
        description: Chamado não encontrado
    """
    
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            dados = request.get_json()

            dados["id"] = chamado_id
            chamados[indice] = dados

            return dados, 200

    return {"mensagem": "Chamado não encontrado"}, 404

@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    """Excluir chamado
    Esta rota remove o chamado correspondente ao identificador informado.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
    responses:
      204:
        description: Chamado removido com sucesso, sem corpo na resposta
      404:
        description: Chamado não encontrado
    """

    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:

            chamados.pop(indice)
            
            return "", 204

    return {"mensagem": "Chamado não encontrado"}, 404