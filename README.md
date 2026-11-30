# Programação para web

- **Autor (a):** Sarah Oliveira Lucas Diógenes

## Objetivo do projeto

Desenvolver a estrutura inicial de uma API de chamados de suporte, utilizando Python e o framework Flask, com gerenciamento do ambiente virtual e das dependências por meio da ferramenta uv.

Nesta primeira etapa, foi implementada a rota GET /, responsável por retornar uma mensagem indicando o funcionamento da API.

Na segunda etapa, foram implementadas as funcionalidades de cadastro, listagem e consulta de chamados por identificador, utilizando estruturas Python para armazenamento dos dados em memória.


## Tecnologias Utilizadas

- Python 3.13.7
- Flask 3.1.3
- uv
- Git e GitHub
- Postman (testes das requisições HTTP)

## Estrutura do projeto

```text
programacao-para-web/
├── .gitignore
├── app.py
├── pyproject.toml
├── README.md
└── uv.lock
```

- `app.py`: código principal da aplicação Flask e definição das rotas da API.
- `pyproject.toml`: configurações do projeto e declaração das dependências.
- `uv.lock`: registro das versões das dependências, garantindo a reprodutibilidade do ambiente.
- `.gitignore`: definição dos arquivos e diretórios que não devem ser versionados.
- `README.md`: documentação do projeto e instruções de instalação e execução.

## Instrução de como instalar as dependências

Com o Python e o uv previamente instalados, acesse a pasta do projeto e execute:

```bash
uv sync --locked
```

## Instrução de como executar a aplicação

Para iniciar o servidor Flask, execute:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Acesso à API

Após iniciar a aplicação, acesse pelo navegador: http://localhost:5000/

No GitHub Codespaces, utilize o endereço disponibilizado pelo encaminhamento da porta 5000.

## Endpoints da API

| Método | Endpoint | Descrição | Status HTTP |
|--------|----------|-----------|-------------|
| GET | `/` | Verifica o funcionamento da API | 200 |
| POST | `/chamados` | Cadastra um novo chamado | 201 |
| GET | `/chamados` | Lista todos os chamados cadastrados | 200 |
| GET | `/chamados/{id}` | Consulta um chamado pelo identificador | 200 ou 404 |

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
    "id": 1,
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media",
    "status": "aberto"
}
```

O identificador é gerado automaticamente pela aplicação, e o status inicial é definido como `aberto`.

### Listagem de chamados — GET /chamados

A requisição retorna o status HTTP 200 OK e um array JSON contendo todos os chamados cadastrados.

Caso não existam chamados cadastrados, a resposta será:

```json
[]
```

### Consulta por identificador — GET /chamados/{id}

A requisição retorna os dados do chamado correspondente ao identificador informado, com status HTTP 200 OK.

Exemplo de acesso ao chamado de identificador 1:

http://localhost:5000/chamados/1

Caso o chamado não exista, a requisição retorna o status HTTP 404 Not Found e o seguinte objeto JSON:

```json
{
    "mensagem": "Chamado não encontrado"
}
```

## Armazenamento dos dados

Os chamados são armazenados em memória, utilizando uma lista de dicionários Python. Os identificadores são inteiros, únicos e gerados sequencialmente durante a execução da aplicação.

Como não há utilização de banco de dados nesta etapa, os dados cadastrados são perdidos ao reiniciar o servidor.

## Verificação do funcionamento

A resposta da API pode ser conferida pelo terminal utilizando:

```bash
curl -i http://localhost:5000/
```

Os testes de cadastro, listagem e consulta de chamados podem ser realizados por meio do Postman, verificando os códigos de status HTTP, os cabeçalhos e os respectivos corpos das respostas.