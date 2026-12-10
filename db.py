import sqlite3
from pathlib import Path

import click
from flask import current_app, g
from flask.cli import with_appcontext

# Conectando ao banco de dados
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row # Forçando o SQLite a retornar os resultados como dicionários, em vez de tuplas.
    return g.db

# Fechando o banco de dados
def close_db(error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()

# Executando as DDL
@click.command("init-db")
@with_appcontext
def init_db_command():
    #Ler o conteúdo do arquivo schema.sql
    schema = Path(__file__).with_name("schema.sql").read_text()
    # Conecta no db
    db = get_db()
    # Executa o conteúdo do arquivo schema.sql
    db.executescript(schema)
    db.commit()

# Registrando os comandos e recursos do banco de dados no app Flask
def init_app(app):
    app.teardown_appcontext(close_db)
    #Adicionando um comando para que seja possível inicializar o banco de dados pelo CLI
    app.cli.add_command(init_db_command)