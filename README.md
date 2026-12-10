# Programação para web

- **Autor (a):** Sarah Oliveira Lucas Diógenes

## Objetivo do projeto

Desenvolver a estrutura inicial de uma API de chamados de suporte, utilizando Python e o framework Flask, com gerenciamento do ambiente virtual e das dependências por meio da ferramenta uv.

Nesta primeira etapa, foi implementada a rota GET /, responsável por retornar uma mensagem indicando o funcionamento da API.

Na segunda etapa, foram implementadas as funcionalidades de cadastro, listagem e consulta de chamados por identificador, utilizando estruturas Python para armazenamento dos dados em memória.

Na terceira etapa, foram implementadas as funcionalidades de atualização e exclusão de chamados, completando as operações do CRUD. Também foi realizada a documentação da API utilizando Flasgger, com Swagger 2.0, e a execução de testes manuais por meio da Swagger UI.

Na quarta etapa, foi implementada a persistência dos dados utilizando o banco de dados SQLite, substituindo o armazenamento em memória. Todas as operações do CRUD foram integradas ao banco de dados, utilizando comandos SQL parametrizados. Também foram implementadas validações dos dados recebidos e realizados testes para verificar a persistência dos registros após a reinicialização da API.


## Tecnologias Utilizadas

- Python 3.13.7
- Flask 3.1.3
- Flasgger
- Swagger 2.0
- Swagger UI
- SQLite
- uv
- Git e GitHub
- Postman (testes das requisições HTTP)

## Estrutura do projeto

```text
programacao-para-web/
├── imagens/
├── instance/
│   └── chamados.sqlite
├── .gitignore
├── app.py
├── db.py
├── pyproject.toml
├── README.md
├── schema.sql
├── TESTES.md
└── uv.lock
```

- `app.py`: código principal da aplicação Flask e definição das rotas da API.
- `db.py`: gerenciamento da conexão com o banco de dados SQLite e configuração do comando de inicialização do banco.
- `schema.sql`: instruções SQL responsáveis pela criação da tabela de chamados.
- `instance/`: diretório local utilizado para armazenar o arquivo do banco de dados.
- `chamados.sqlite`: arquivo do banco de dados SQLite, criado durante a inicialização.
- `pyproject.toml`: configurações do projeto e declaração das dependências.
- `uv.lock`: registro das versões das dependências, garantindo a reprodutibilidade do ambiente.
- `.gitignore`: definição dos arquivos e diretórios que não devem ser versionados.
- `README.md`: documentação do projeto e instruções de instalação e execução.
- `TESTES.md`: registro dos cenários e resultados dos testes manuais realizados pela Swagger UI.
- `imagens/`: capturas de tela utilizadas como evidências dos testes realizados.

O diretório `instance/` e o arquivo do banco de dados não são versionados no GitHub. Eles são gerados localmente durante a preparação e inicialização da aplicação.

## Requisitos para execução do projeto

- Python 3.13.7
- uv
- Git, caso o projeto seja obtido por meio da clonagem do repositório.

O SQLite é utilizado por meio do módulo sqlite3, disponibilizado pela biblioteca padrão do Python, não sendo necessária a instalação de um servidor de banco de dados separado.

## Instrução de como clonar o repositório

```bash
git clone https://github.com/Sarah-Oliver-SOL/programacao-para-web.git
cd programacao-para-web
```

## Instrução de como instalar as dependências

Com o Python e o uv previamente instalados, acesse a pasta do projeto e execute:

```bash
uv sync --locked
```
Esse comando instala as dependências do projeto, incluindo Flask e Flasgger, conforme as versões registradas no arquivo `uv.lock`.

## Instrução de como inicializar o banco de dados

Antes de iniciar a aplicação pela primeira vez, execute:

```bash
uv run flask --app app init-db
```

Esse comando executa as instruções contidas no arquivo `schema.sql`, criando o banco de dados SQLite e a tabela de chamados.

O banco de dados será armazenado no seguinte caminho:

```text
instance/chamados.sqlite
```

A criação da tabela utiliza a instrução CREATE TABLE IF NOT EXISTS, permitindo que o comando de inicialização seja executado novamente sem apagar os registros existentes.

## Instrução de como executar a aplicação

Após instalar as dependências e inicializar o banco de dados, execute:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Acesso à API

Após iniciar a aplicação, acesse pelo navegador: http://localhost:5000/

No GitHub Codespaces, utilize o endereço disponibilizado pelo encaminhamento da porta 5000.

## Documentação da API

A documentação da API foi desenvolvida utilizando Flasgger, seguindo a especificação Swagger 2.0.

As operações foram documentadas por meio de docstrings, contendo suas descrições, agrupamento por tags, parâmetros, campos obrigatórios, exemplos de requisições e códigos de resposta HTTP.

A documentação pode ser acessada nos seguintes endereços:

| Recurso | Endereço |
|---------|----------|
| Swagger UI | http://localhost:5000/apidocs/ |
| Especificação JSON | http://localhost:5000/apispec_1.json |

A Swagger UI permite visualizar a documentação e executar as operações da API diretamente pelo navegador.

## Endpoints da API

| Método | Endpoint | Descrição | Status HTTP |
|--------|----------|-----------|-------------|
| GET | `/` | Verifica o funcionamento da API | 200 |
| POST | `/chamados` | Cadastra um novo chamado | 201 ou 400 |
| GET | `/chamados` | Lista todos os chamados cadastrados | 200 |
| GET | `/chamados/{id}` | Consulta um chamado pelo identificador | 200 ou 404 |
| PUT | `/chamados/{id}` | Atualiza um chamado existente | 200, 400 ou 404 |
| DELETE | `/chamados/{id}` | Exclui um chamado existente | 204 ou 404 |

### Rota inicial — GET /

A requisição GET / deverá retornar:

- Status HTTP: 200 OK
- Content-Type: application/json

Corpo da resposta:

```json
{
    "mensagem": "API de chamados em funcionamento"
}
```

### Cadastro de chamados — POST /chamados

Para cadastrar um chamado, envie uma requisição POST com o cabeçalho Content-Type: application/json e um objeto JSON contendo os dados do chamado.

Exemplo de requisição:

```json
{
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
}
```

A requisição deverá retornar o status HTTP 201 Created e os dados do chamado cadastrado:

```json
{
    "mensagem": "Chamado criado",
    "chamado": {
        "id": 1,
        "titulo": "Impressora sem conexão",
        "descricao": "A impressora do laboratório não aparece na rede.",
        "solicitante": "Ana",
        "prioridade": "media",
        "status": "aberto"
    }
}
```

O identificador é gerado automaticamente pelo SQLite, e o status inicial é definido como `aberto`, conforme estabelecido no arquivo `schema.sql`.

O identificador apresentado no exemplo é ilustrativo. Nas operações posteriores, deve ser utilizado o ID efetivamente retornado pela API.

Caso algum campo obrigatório esteja vazio, ausente ou não contenha um texto válido, a requisição retorna o status HTTP 400 Bad Request.

Exemplo de resposta para o campo titulo vazio:

```json
{
    "mensagem": "O campo 'titulo' está vazio. Por favor, preencha-o corretamente."
}
```

### Listagem de chamados — GET /chamados

A requisição consulta os registros armazenados no SQLite e retorna o status HTTP 200 OK, com um array JSON contendo todos os chamados cadastrados.

Caso não existam chamados cadastrados, a resposta será:

```json
[]
```

### Consulta por identificador — GET /chamados/{id}

A requisição retorna os dados do chamado correspondente ao identificador informado, com status HTTP 200 OK.

Exemplo de acesso ao chamado de identificador 1:

http://localhost:5000/chamados/1

O identificador utilizado na consulta deve corresponder a um chamado existente no banco de dados.

Caso o chamado não exista, a requisição retorna o status HTTP 404 Not Found e o seguinte objeto JSON:

```json
{
    "mensagem": "Chamado não encontrado"
}
```

### Atualização de chamados — PUT /chamados/{id}

Para atualizar um chamado existente, envie uma requisição PUT informando o identificador do chamado na URL e um objeto JSON contendo os campos editáveis.

Exemplo de requisição para o chamado de identificador 1:

```json
{
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório está sendo reparada.",
    "solicitante": "Ana",
    "status": "em_andamento",
    "prioridade": "alta"
}
```

A requisição deverá retornar o status HTTP 200 OK e os dados do chamado atualizado:

```json
{
    "id": 1,
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório está sendo reparada.",
    "solicitante": "Ana",
    "status": "em_andamento",
    "prioridade": "alta"
}
```

A atualização é persistida no banco de dados, preservando o identificador original e sem modificar os demais chamados cadastrados.

Caso algum campo obrigatório esteja vazio, ausente ou não contenha um texto válido, a requisição retorna o status HTTP 400 Bad Request.

Exemplo de resposta para o campo status vazio:

```json
{
    "mensagem": "O campo 'status' está vazio. Por favor, preencha-o corretamente."
}
```

Caso os dados enviados sejam válidos, mas o chamado não exista, a requisição retorna o status HTTP 404 Not Found:

```json
{
    "mensagem": "Chamado não encontrado"
}
```

### Exclusão de chamados — DELETE /chamados/{id}

Para excluir um chamado, envie uma requisição DELETE informando o identificador correspondente na URL.

Quando a exclusão for realizada com sucesso, a API retorna o status HTTP 204 No Content, sem corpo na resposta.

Caso o chamado não exista, a requisição retorna o status HTTP 404 Not Found:

```json
{
    "mensagem": "Chamado não encontrado"
}
```

## Armazenamento dos dados

A partir da quarta etapa, os chamados passaram a ser armazenados de forma persistente no banco de dados SQLite, substituindo a lista de dicionários Python utilizada anteriormente.

O banco de dados possui uma tabela denominada chamados, com os seguintes campos:

| Campo | Tipo | Descrição |
|-------|------|-----------|
| id | INTEGER | Identificador único, chave primária e gerado automaticamente |
| titulo | TEXT | Título do chamado |
| descricao | TEXT | Descrição do problema relatado |
| solicitante | TEXT | Nome do solicitante |
| prioridade | TEXT | Prioridade do chamado |
| status | TEXT | Situação do chamado, com valor inicial aberto |

Os campos textuais são obrigatórios, conforme definido no arquivo `schema.sql`.

Os identificadores são gerados automaticamente pelo SQLite, utilizando AUTOINCREMENT, dispensando a utilização de um contador global na aplicação.

As operações de cadastro, listagem, consulta, atualização e exclusão são realizadas diretamente no banco de dados por meio dos comandos SQL INSERT, SELECT, UPDATE e DELETE.

Diferentemente das etapas anteriores, os dados permanecem armazenados mesmo após o encerramento ou a reinicialização do servidor Flask.

## Validação dos dados

As operações de cadastro e atualização utilizam a função `validar_dados()`, responsável por verificar os dados recebidos antes da execução dos comandos SQL.

A função verifica se os dados recebidos correspondem a um objeto JSON e se os campos obrigatórios contém valores textuais não vazios.

Caso seja identificada alguma inconsistência, a API retorna HTTP 400, impedindo a execução da operação de cadastro ou atualização.

## Utilização do banco de dados

Os comandos SQL que recebem valores externos utilizam parâmetros representados pelo símbolo ?, evitando a concatenação direta dos dados recebidos nas instruções SQL e contribuindo para a prevenção de SQL Injection.

As operações que modificam o banco de dados utilizam o bloco with db, responsável pelo gerenciamento da transação, confirmando as alterações quando a execução termina sem erros.

A conexão com o banco de dados é gerenciada pelo arquivo `db.py` e encerrada ao final do contexto da aplicação Flask.

## Verificação do funcionamento

A resposta da API pode ser conferida pelo terminal utilizando:

```bash
curl -i http://localhost:5000/
```

As operações da API podem ser testadas por meio do Postman ou diretamente pela Swagger UI.

Na quarta etapa, os testes manuais foram realizados pela Swagger UI, contemplando os seguintes cenários:

- Listagem inicial dos chamados.
- Cadastro de dois chamados diferentes.
- Persistência dos chamados cadastrados após a reinicialização da API.
- Atualização do primeiro chamado.
- Persistência da atualização após a reinicialização da API.
- Preservação do segundo chamado após a atualização.
- Exclusão do primeiro chamado.
- Persistência da exclusão após a reinicialização da API.
- Preservação do segundo chamado após a exclusão.
- Consulta, atualização e exclusão de identificadores inexistentes.
- Validação dos dados no cadastro.
- Validação dos dados na atualização.
- Inicialização do banco de dados sem perda dos registros existentes.
- Listagem de chamados em um banco de dados vazio.

Os quatorze cenários foram executados com sucesso, demonstrando o funcionamento das operações do CRUD, a persistência dos dados e o tratamento das situações testadas.

Os resultados esperados, os resultados observados, os objetos JSON enviados e as evidências dos testes estão registrados no arquivo [TESTES.md](TESTES.md).