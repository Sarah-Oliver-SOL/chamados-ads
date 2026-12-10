from flask import Flask, request, jsonify
from flasgger import Swagger

from pathlib import Path
from db import init_app, get_db

#Criando a aplicação Flask, ou seja, nossa API
app = Flask(__name__)

#Criando uma pasta para salvar o banco de dados
Path("instance").mkdir(parents=True, exist_ok=True)
#Colocando o nome da pasta + arquivo de bd no config["DATASET"]
app.config["DATABASE"] = str(Path("instance") / "chamados.sqlite")
#Inicializando a aplicação registrando o banco de dados
init_app(app)

#Criando a documentação automática da API
swagger = Swagger (app, template={
    "swagger": "2.0",
    "info":{
        "title": "API de Chamados",
        "version": "0.1",
        "description": "Projeto da disciplina ADS0021",
    }
})

def validar_dados(dados, campos):
    if not isinstance(dados, dict):
        return "Envie um objeto JSON"
    for campo in campos:
        valor = dados.get(campo, None)
        if not isinstance(valor, str) or not valor.strip():
            return f"O campo '{campo}' está vazio. Por favor, preencha-o corretamente."
    return None
    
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
      400:
        description: Dados inválidos ou campos obrigatórios não preenchidos
    """
    
    dados =  request.get_json()

    #Validando os dados recebidos
    erro = validar_dados(dados, ["titulo", "descricao", "solicitante", "prioridade"])

    if erro:
        return {"mensagem": erro}, 400

    #Salvando no banco de dados
    db = get_db()

    with db:
        cursor = db.execute(
            "INSERT INTO chamados (titulo, descricao, solicitante, prioridade)" 
            "VALUES (?, ?, ?, ?)",
            (dados["titulo"].strip(), dados["descricao"].strip(), dados["solicitante"].strip(), dados["prioridade"].strip())
        )

    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (cursor.lastrowid,)).fetchone()

    return {
        "mensagem": "Chamado criado",
        "chamado": dict(chamado)
    },201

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

    # Conectando ao banco de dados
    db = get_db()

    # Consultando todos os chamados cadastrados
    chamados = db.execute("SELECT * FROM chamados").fetchall()

    # Convertendo os registros em dicionários
    lista = []

    for chamado in chamados:
        lista.append(dict(chamado))

    return lista, 200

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
    
    # Conectando ao banco de dados
    db = get_db()

    # Consultando o chamado pelo identificador
    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (chamado_id,)).fetchone()

    # Verificando se o chamado existe
    if chamado is None:
        return {"mensagem": "Chamado não encontrado"}, 404

    return dict(chamado), 200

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
      400:
        description: Dados inválidos
      404:
        description: Chamado não encontrado
    """
    
    dados = request.get_json()

    # Validando os dados recebidos
    erro = validar_dados(dados,["titulo", "descricao", "solicitante", "status", "prioridade"])

    if erro:
        return {"mensagem": erro}, 400

    # Conectando ao banco de dados
    db = get_db()

    # Atualizando o chamado no banco de dados
    with db:
        cursor = db.execute(
          "UPDATE chamados "
          "SET titulo = ?, descricao = ?, solicitante = ?, "
          "status = ?, prioridade = ? "
          "WHERE id = ?",
          (dados["titulo"].strip(),dados["descricao"].strip(),dados["solicitante"].strip(),dados["status"].strip(),dados["prioridade"].strip(),chamado_id)
        )

    # Verificando se o chamado existe
    if cursor.rowcount == 0:
        return {"mensagem": "Chamado não encontrado"}, 404

    # Consultando o chamado atualizado
    chamado = db.execute("SELECT * FROM chamados WHERE id = ?",(chamado_id,)).fetchone()

    return dict(chamado), 200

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

    # Conectando ao banco de dados
    db = get_db()

    # Excluindo o chamado do banco de dados
    with db:
        cursor = db.execute(
            "DELETE FROM chamados WHERE id = ?",
            (chamado_id,)
        )

    # Verificando se o chamado existe
    if cursor.rowcount == 0:
        return {"mensagem": "Chamado não encontrado"}, 404

    return "", 204