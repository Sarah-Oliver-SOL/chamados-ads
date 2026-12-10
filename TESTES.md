
# Testes manuais da API de Chamados

- **Autora:** Sarah Oliveira Lucas Diógenes
- **Disciplina:** Programação para Web
- **Atividade:** Semana 04 — Persistência de dados com SQLite

## Objetivo

Verificar o funcionamento das operações de cadastro, listagem, consulta, atualização e exclusão de chamados utilizando o banco de dados SQLite.

Os testes também buscam verificar a persistência dos dados após a reinicialização da API, a validação dos campos obrigatórios, o tratamento de identificadores inexistentes e a inicialização do banco de dados sem perda dos registros existentes.

## Ambiente de testes

- Python 3.13.7
- Flask 3.1.3
- Flasgger 0.9.7.1
- Swagger 2.0
- Swagger UI
- SQLite
- Visual Studio Code
- Windows

Os testes foram realizados manualmente pela Swagger UI, com os dados armazenados no banco de dados SQLite, localizado no arquivo instance/chamados.sqlite.


## Teste 1 — Listagem inicial dos chamados

**Operação:** GET /chamados

**Resultado esperado:** HTTP 200 e um array JSON contendo os registros existentes no banco de dados.

**Resultado observado:** HTTP 200 OK, com a listagem dos chamados cadastrados anteriormente.

**Resultado do teste:** Sucesso.

**Evidência do teste:**
![Teste 1 - Listagem sem registros](imagens/semana-04-teste-01-listagem-inicial.png)

## Teste 2 — Cadastrar dois chamados diferentes

**Operação:** POST /chamados

**Resultado esperado:** HTTP 201 em ambos os cadastros, com identificadores distintos gerados automaticamente pelo SQLite e status inicial aberto.

### Primeiro chamado

JSON enviado:

```json
{
    "titulo": "Computador não liga",
    "descricao": "O computador do laboratório não apresenta sinais de funcionamento.",
    "solicitante": "Carlos",
    "prioridade": "alta"
}
```

**Resultado observado:** HTTP 201 Created, com a geração do identificador 8 e do status inicial aberto.

**Evidência do teste:**
![Teste 2 - Cadastro do primeiro chamado](imagens/semana-04-teste-02-cadastro-01.png)


### Segundo chamado

JSON enviado:

```json
{
    "titulo": "Internet instável",
    "descricao": "A conexão com a internet apresenta interrupções frequentes.",
    "solicitante": "Mariana",
    "prioridade": "media"
}

```

**Resultado observado:** HTTP 201 Created, com a geração do identificador 9 e do status inicial aberto.

Os identificadores 8 e 9 foram obtidos diretamente das respostas da API e utilizados nos testes posteriores.

## Teste 3 — Verificar a persistência dos chamados cadastrados

Após o cadastro dos dois chamados, o servidor Flask foi encerrado e iniciado novamente utilizando o comando:

```bash
uv run flask --app app run
```

**Operações:** GET /chamados/8 e GET /chamados/9

**Resultado esperado:** HTTP 200 em ambas as consultas, com todos os dados originais preservados após a reinicialização da API.

**Resultado observado:** 
- ID 8: HTTP 200 OK, com os dados do chamado referente ao computador.
- ID 9: HTTP 200 OK, com os dados do chamado referente à conexão com a internet.

Os registros permaneceram armazenados no SQLite mesmo após o encerramento e a reinicialização da aplicação.

**Resultado do teste:** Sucesso.

**Evidência do teste:**
![Teste 3 - Persistência do chamado de ID 8](imagens/semana-04-teste-02-cadastro-01.png)

## Teste 4 — Atualizar o primeiro chamado

**Operação:** PUT /chamados/8

JSON enviado:

```json
{
    "titulo": "Computador em manutenção",
    "descricao": "O computador foi encaminhado para manutenção técnica.",
    "solicitante": "Carlos",
    "prioridade": "media",
    "status": "em_andamento"
}
```

**Resultado esperado:** HTTP 200, com os campos atualizados e o identificador original preservado.

**Resultado observado:** HTTP 200 OK, com o seguinte corpo de resposta:

```json
{
    "id": 8,
    "titulo": "Computador em manutenção",
    "descricao": "O computador foi encaminhado para manutenção técnica.",
    "solicitante": "Carlos",
    "prioridade": "media",
    "status": "em_andamento"
}
```

Foram atualizados os campos titulo, descricao, prioridade e status, mantendo o identificador original.


**Resultado do teste:** Sucesso.

**Evidência do teste:**
![Teste 4 - Atualizar o primeiro chamado](imagens/semana-04-teste-04-atualizacao-id-8.png)

## Teste 5 — Verificar a persistência da atualização

Após a atualização do chamado de ID 8, o servidor Flask foi encerrado e iniciado novamente.

**Operação:** GET /chamados/8

**Resultado esperado:** HTTP 200, com os dados atualizados e o identificador original preservado.

**Resultado observado:** HTTP 200 OK, com o seguinte corpo de resposta:

```json
{
    "id": 8,
    "titulo": "Computador em manutenção",
    "descricao": "O computador foi encaminhado para manutenção técnica.",
    "solicitante": "Carlos",
    "prioridade": "media",
    "status": "em_andamento"
}
```

Os dados atualizados permaneceram armazenados no banco de dados após a reinicialização da API.

**Resultado do teste:** Sucesso.

**Evidência do teste:**
![Teste 5 - Persistência da atualização](imagens/semana-04-teste-05-persistencia-atualizacao.png)

## Teste 6 — Verificar a preservação do segundo chamado após a atualização

**Operação:** GET /chamados/9

**Resultado esperado:** HTTP 200, com todos os dados originais do segundo chamado preservados.

**Resultado observado:** HTTP 200 OK, com o seguinte corpo de resposta:

```json
{
    "id": 9,
    "titulo": "Internet instável",
    "descricao": "A conexão com a internet apresenta interrupções frequentes.",
    "solicitante": "Mariana",
    "prioridade": "media",
    "status": "aberto"
}
```

A atualização do chamado de ID 8 não modificou os dados do chamado de ID 9.

**Resultado do teste:** Sucesso.

**Evidência do teste:**
![Teste 6 - Preservação do segundo chamado](imagens/semana-04-teste-06-preservacao-id-9.png)

## Teste 7 — Excluir o primeiro chamado

**Operação:** DELETE /chamados/8

**Resultado esperado:** HTTP 204, sem corpo na resposta.

**Resultado observado:** HTTP 204 No Content, sem corpo na resposta.

**Resultado do teste:** Sucesso.

**Evidência do teste:**
![Teste 7 - Excluir o primeiro chamado](imagens/semana-04-teste-07-exclusao-id-8.png)

## Teste 8 — Verificar a persistência da exclusão

Após a exclusão do chamado de ID 8, o servidor Flask foi encerrado e iniciado novamente.

**Operação:** GET /chamados/8

**Resultado esperado:** HTTP 404 e mensagem informando que o chamado não foi encontrado.

**Resultado observado:** HTTP 404 Not Found, com o seguinte corpo de resposta:

```json
{
    "mensagem": "Chamado não encontrado"
}
```

O chamado permaneceu excluído do banco de dados mesmo após a reinicialização da API.

**Resultado do teste:** Sucesso.

**Evidência do teste:**
![Teste 8 - Persistência da exclusão](imagens/semana-04-teste-08-persistencia-exclusao.png)

## Teste 9 — Verificar a preservação do segundo chamado após a exclusão

**Operação:** GET /chamados/9

**Resultado esperado:** HTTP 200, com todos os dados originais do segundo chamado preservados.


**Resultado observado:** HTTP 200 OK, com o seguinte corpo de resposta:

```json
{
    "id": 9,
    "titulo": "Internet instável",
    "descricao": "A conexão com a internet apresenta interrupções frequentes.",
    "solicitante": "Mariana",
    "prioridade": "media",
    "status": "aberto"
}
```

A exclusão do chamado de ID 8 não comprometeu os dados do chamado de ID 9.

**Resultado do teste:** Sucesso.

## Teste 10 — Consultar, atualizar e excluir um chamado inexistente

**Operações:**

- GET /chamados/8
- PUT /chamados/8
- DELETE /chamados/8

Foi utilizado o identificador 8, correspondente ao chamado excluído anteriormente.

JSON enviado na tentativa de atualização:

```json
{
    "titulo": "Computador em manutenção",
    "descricao": "O computador foi encaminhado para manutenção técnica.",
    "solicitante": "Carlos",
    "prioridade": "media",
    "status": "em_andamento"
}
```

**Resultado esperado:** HTTP 404 nas três operações, sem alterar os registros existentes.

**Resultado observado:** HTTP 404 Not Found nas três operações, com a seguinte mensagem:

```json
{
    "mensagem": "Chamado não encontrado"
}
```

Após as tentativas, foi realizada uma consulta ao chamado de ID 9, que retornou HTTP 200, com todos os dados originais preservados.

**Resultado do teste:** Sucesso.

## Teste 11 — Validar os dados no cadastro de chamados

**Operação:** POST /chamados

JSON enviado:

```json
{
    "titulo": "",
    "descricao": "Teste de validação dos dados.",
    "solicitante": "Carlos",
    "prioridade": "alta"
}
```

**Resultado esperado:** HTTP 400, impedindo o cadastro de um chamado com campo obrigatório vazio.

**Resultado observado:** HTTP 400 Bad Request, com o seguinte corpo de resposta:

```json
{
    "mensagem": "O campo 'titulo' está vazio. Por favor, preencha-o corretamente."
}
```

Após a tentativa de cadastro, foi realizada uma nova listagem dos chamados, confirmando que nenhum novo registro foi inserido no banco de dados.

**Resultado do teste:** Sucesso.

**Evidência do teste:**

![Teste 11 - Validação do cadastro](imagens/semana-04-teste-11-validacao-post.png)

## Teste 12 — Validar os dados na atualização de chamados

**Operação:** PUT /chamados/9

JSON enviado:

```json
{
    "titulo": "Internet instável",
    "descricao": "A conexão com a internet apresenta interrupções frequentes.",
    "solicitante": "Mariana",
    "prioridade": "alta",
    "status": ""
}
```

**Resultado esperado:** HTTP 400, impedindo a atualização do chamado com campo obrigatório vazio.

**Resultado observado:** HTTP 400 Bad Request, com o seguinte corpo de resposta:

```json
{
    "mensagem": "O campo 'status' está vazio. Por favor, preencha-o corretamente."
}
```

Posteriormente, foi realizada uma consulta ao chamado de ID 9, que retornou HTTP 200, com todos os dados originais preservados.

A prioridade permaneceu como media e o status permaneceu como aberto, demonstrando que a tentativa de atualização inválida não modificou o registro.

**Resultado do teste:** Sucesso.

**Evidências do teste:**

![Teste 12 - Validação da atualização](imagens/semana-04-teste-12-validacao-put.png)

## Teste 13 — Inicializar o banco sem apagar os registros existentes

Inicialmente, foi realizada a listagem dos chamados cadastrados no banco de dados.

Em seguida, o servidor Flask foi encerrado e o comando de inicialização do banco foi executado novamente:

```bash
uv run flask --app app init-db
```

Após a execução do comando, o servidor foi iniciado:

```bash
uv run flask --app app run
```

**Operações:**

- Inicialização do banco de dados.
- GET /chamados
- GET /chamados/9

**Resultado esperado:** execução do comando init-db sem erros, com a preservação dos registros existentes e retorno HTTP 200 nas consultas.

**Resultado observado:** o comando foi executado sem apresentar erros. A listagem dos chamados confirmou que os registros existentes foram preservados. A consulta ao chamado de ID 9 retornou HTTP 200, com todos os dados originais.

A preservação dos registros é garantida pela utilização da instrução CREATE TABLE IF NOT EXISTS no arquivo schema.sql, que evita a recriação da tabela quando ela já existe.

**Resultado do teste:** Sucesso.

**Evidências do teste:**

![Teste 13 - Validação de banco sem apagar dados](imagens/semana-04-teste-13-banco-dados.png)

## Teste 14 — Listar os chamados em um banco de dados vazio

Para realizar este teste sem excluir os registros existentes, o arquivo do banco de dados original foi temporariamente renomeado e um novo banco foi criado por meio do comando init-db.

**Operação:** GET /chamados

**Resultado esperado:** HTTP 200 e um array JSON vazio.

**Resultado observado:** HTTP 200 OK, com o seguinte corpo de resposta:

```json
[]
```

Após a realização do teste, o banco de dados original foi restaurado e o servidor Flask foi iniciado novamente.

A consulta ao chamado de ID 9 confirmou que o registro permaneceu disponível após a restauração do banco original.

**Resultado do teste:** Sucesso.

**Evidência do teste:**

![Teste 14 - Listagem de um banco vazio](imagens/semana-04-teste-14-banco-vazio.png)

## Correções realizadas durante o desenvolvimento

### Erro de serialização JSON

Durante a implementação da operação POST, foi identificado um erro HTTP 500 provocado pela utilização da função jsonify() dentro do dicionário retornado pela aplicação.

O erro foi corrigido substituindo jsonify(dict(chamado)) por dict(chamado), permitindo que o próprio Flask realizasse a conversão da resposta para JSON.

Após as correções, a operação de cadastro foi novamente testada pela Swagger UI, retornando HTTP 201 e os dados do chamado cadastrado.


## Conclusão

Os quatorze cenários de testes foram executados pela Swagger UI com sucesso, demonstrando o funcionamento das operações do CRUD de chamados utilizando o banco de dados SQLite.

Os testes comprovaram a persistência das operações de cadastro, atualização e exclusão após a reinicialização da API, bem como a preservação dos demais registros.

Também foi verificado o funcionamento das validações dos campos obrigatórios, o tratamento de identificadores inexistentes, a listagem de um banco de dados vazio e a inicialização do banco sem perda dos registros existentes.

A documentação da API foi disponibilizada nos seguintes endereços:

- Swagger UI: /apidocs/
- Especificação JSON: /apispec_1.json

