# Programação para web

- **Autor (a):** Sarah Oliveira Lucas Diógenes

## Objetivo do projeto

Desenvolver a estrutura inicial de uma API de chamados de suporte, utilizando Python e o framework Flask, com gerenciamento do ambiente virtual e das dependências por meio da ferramenta uv.

Nesta primeira etapa, foi implementada a rota GET /, responsável por retornar uma mensagem indicando o funcionamento da API.

Na segunda etapa, foram implementadas as funcionalidades de cadastro, listagem e consulta de chamados por identificador, utilizando estruturas Python para armazenamento dos dados em memória.

Na terceira etapa, foram implementadas as funcionalidades de atualização e exclusão de chamados, completando as operações do CRUD. Também foi realizada a documentação da API utilizando Flasgger, com Swagger 2.0, e a execução de testes manuais por meio da Swagger UI.


## Tecnologias Utilizadas

- Python 3.13.7
- Flask 3.1.3
- Flasgger
- Swagger 2.0
- Swagger UI
- uv
- Git e GitHub
- Postman (testes das requisições HTTP)

## Estrutura do projeto

```text
programacao-para-web/
├── imagens/
├── .gitignore
├── app.py
├── pyproject.toml
├── README.md
├── TESTES.md
└── uv.lock
```

- `app.py`: código principal da aplicação Flask e definição das rotas da API.
- `pyproject.toml`: configurações do projeto e declaração das dependências.
- `uv.lock`: registro das versões das dependências, garantindo a reprodutibilidade do ambiente.
- `.gitignore`: definição dos arquivos e diretórios que não devem ser versionados.
- `README.md`: documentação do projeto e instruções de instalação e execução.
- `TESTES.md`: registro dos cenários e resultados dos testes manuais realizados pela Swagger UI.
- `imagens/`: capturas de tela utilizadas como evidências dos testes realizados.

## Instrução de como instalar as dependências

Com o Python e o uv previamente instalados, acesse a pasta do projeto e execute:

```bash
uv sync --locked
```
Esse comando instala as dependências do projeto, incluindo Flask e Flasgger, conforme as versões registradas no arquivo `uv.lock`.

## Instrução de como executar a aplicação

Para iniciar o servidor Flask, execute:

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
| POST | `/chamados` | Cadastra um novo chamado | 201 |
| GET | `/chamados` | Lista todos os chamados cadastrados | 200 |
| GET | `/chamados/{id}` | Consulta um chamado pelo identificador | 200 ou 404 |
| PUT | `/chamados/{id}` | Atualiza um chamado existente | 200 ou 404 |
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

O identificador original é preservado, e a atualização não modifica os demais chamados cadastrados.

Caso o chamado não exista, a requisição retorna o status HTTP 404 Not Found:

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

Os chamados são armazenados em memória, utilizando uma lista de dicionários Python. Os identificadores são inteiros, únicos e gerados sequencialmente durante a execução da aplicação.

Como não há utilização de banco de dados nesta etapa, os dados cadastrados são perdidos ao reiniciar o servidor.

## Verificação do funcionamento

A resposta da API pode ser conferida pelo terminal utilizando:

```bash
curl -i http://localhost:5000/
```

As operações da API podem ser testadas por meio do Postman ou diretamente pela Swagger UI.

Na terceira etapa, os testes manuais do CRUD foram realizados pela Swagger UI, contemplando os seguintes cenários:

- Listagem sem registros.
- Cadastro de dois chamados diferentes.
- Listagem dos chamados cadastrados.
- Consulta de cada chamado pelo identificador.
- Atualização do primeiro chamado.
- Consulta dos chamados após a atualização.
- Exclusão do primeiro chamado.
- Consulta do chamado excluído.
- Listagem dos chamados após a exclusão.
- Atualização e exclusão de um identificador inexistente.

Os resultados esperados, os resultados observados, os objetos JSON enviados e as evidências dos testes estão registrados no arquivo [TESTES.md](TESTES.md).