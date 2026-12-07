
# Testes manuais da API de Chamados

- **Autora:** Sarah Oliveira Lucas Diógenes
- **Disciplina:** Programação para Web
- **Atividade:** Semana 03 — CRUD e documentação da API
- **Data dos testes:** 07/12/2026

## Objetivo

Verificar o funcionamento das operações de cadastro, listagem, consulta, atualização e exclusão de chamados, bem como o tratamento de identificadores inexistentes.

## Ambiente de testes

- Python 3.13.7
- Flask 3.1.3
- Flasgger 0.9.7.1
- Swagger 2.0
- Swagger UI
- Visual Studio Code
- Windows

Os testes foram realizados manualmente pela Swagger UI, com os dados armazenados em memória.

### Interface da documentação da API

A imagem abaixo apresenta as operações da API documentadas
por meio do Flasgger e disponibilizadas na Swagger UI.

![Documentação da API na Swagger UI](imagens/swagger-ui.png)

## Teste 1 — Listar sem registros

**Operação:** GET /chamados

**Resultado esperado:** HTTP 200 e um array JSON vazio.

**Resultado observado:** HTTP 200 OK, com o seguinte corpo de resposta:

```json
[]
```

**Resultado do teste:** Sucesso.

**Evidência do teste:**
![Teste 1 - Listagem sem registros](imagens/teste-01-listagem-vazia.png)

## Teste 2 — Cadastrar dois chamados diferentes

**Operação:** POST /chamados

**Resultado esperado:** HTTP 201 em ambos os cadastros, com identificadores distintos e status inicial aberto.

### Primeiro chamado

JSON enviado:

```json
{
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
}
```

**Resultado observado:** HTTP 201 Created, com a geração do identificador 1 e do status inicial aberto.

### Segundo chamado

JSON enviado:

```json
{
    "titulo": "Projetor sem imagem",
    "descricao": "O projetor do laboratório não exibe a imagem do computador.",
    "solicitante": "Mariana",
    "prioridade": "alta"
}
```

**Resultado observado:** Chamado cadastrado com identificador 2 e status inicial aberto, conforme confirmado pela listagem posterior. O código HTTP individual do segundo cadastro não foi registrado.

**Resultado do teste:** Sucesso no cadastro dos dois registros, com confirmação parcial dos códigos HTTP.

**Evidência do teste:**
![Teste 2 - Cadastrar dois chamados diferentes](imagens/teste-02-cadastro.png)

## Teste 3 — Listar os chamados cadastrados

**Operação:** GET /chamados

**Resultado esperado:** HTTP 200 e um array JSON contendo os dois chamados cadastrados.

**Resultado observado:** HTTP 200 OK, com o seguinte corpo de resposta:

```json
[
    {
        "descricao": "A impressora do laboratório não aparece na rede.",
        "id": 1,
        "prioridade": "media",
        "solicitante": "Ana",
        "status": "aberto",
        "titulo": "Impressora sem conexão"
    },
    {
        "descricao": "O projetor do laboratório não exibe a imagem do computador.",
        "id": 2,
        "prioridade": "alta",
        "solicitante": "Mariana",
        "status": "aberto",
        "titulo": "Projetor sem imagem"
    }
]
```

**Resultado do teste:** Sucesso.

**Evidência do teste:**
![Teste 3 - Listar os chamados cadastrados](imagens/teste-03-listagem.png)

## Teste 4 — Consultar cada chamado pelo ID

**Operações:**

- GET /chamados/1
- GET /chamados/2

**Resultado esperado:** HTTP 200 em ambas as consultas, com os dados correspondentes aos identificadores informados.

**Resultado observado:**

- ID 1: HTTP 200 OK, retornando o chamado da impressora.
- ID 2: consulta realizada, conforme confirmação durante os testes, sem registro individual do código HTTP.

**Resultado do teste:** Sucesso relatado.

**Evidência do teste:**
![Teste 4 - Consultar cada chamado pelo ID](imagens/teste-04-consulta.png)

## Teste 5 — Atualizar o primeiro chamado

**Operação:** PUT /chamados/1

JSON enviado:

```json
{
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório está sendo reparada.",
    "solicitante": "Ana",
    "status": "em_andamento",
    "prioridade": "alta"
}
```

**Resultado esperado:** HTTP 200, com os campos atualizados e o identificador original preservado.

**Resultado observado:** HTTP 200 OK, com o seguinte corpo de resposta:

```json
{
    "descricao": "A impressora do laboratório está sendo reparada.",
    "id": 1,
    "prioridade": "alta",
    "solicitante": "Ana",
    "status": "em_andamento",
    "titulo": "Impressora sem conexão"
}
```

Foram atualizados os campos descricao, prioridade e status, mantendo o identificador original.

**Resultado do teste:** Sucesso.

**Evidência do teste:**
![Teste 5 - Atualizar o primeiro chamado](imagens/teste-05-atualizacao.png)

## Teste 6 — Consultar os dois chamados novamente

**Operações:**

- GET /chamados/1
- GET /chamados/2

**Resultado esperado:** HTTP 200 em ambas as consultas, com o primeiro chamado atualizado e o segundo preservado.

**Resultado observado:** Consultas realizadas e confirmadas durante a sequência de testes, sem registro individual dos códigos HTTP.

A preservação dos dados do segundo chamado também foi comprovada nas listagens posteriores.

**Resultado do teste:** Sucesso relatado.

## Teste 7 — Excluir o primeiro chamado

**Operação:** DELETE /chamados/1

**Resultado esperado:** HTTP 204, sem corpo na resposta.

**Resultado observado:** HTTP 204 No Content, sem corpo na resposta.

**Resultado do teste:** Sucesso.

**Evidência do teste:**
![Teste 7 - Excluir o primeiro chamado](imagens/teste-07-exclusao.png)

## Teste 8 — Consultar o chamado excluído

**Operação:** GET /chamados/1

**Resultado esperado:** HTTP 404 e mensagem informando que o chamado não foi encontrado.

**Resultado observado:**

```json
{
    "mensagem": "Chamado não encontrado"
}
```

A mensagem retornada corresponde ao resultado esperado. O código HTTP não foi registrado individualmente.

**Resultado do teste:** Sucesso quanto ao conteúdo da resposta.

## Teste 9 — Listar novamente os chamados

**Operação:** GET /chamados

**Resultado esperado:** HTTP 200 e apenas o segundo chamado na lista.

**Resultado observado:** HTTP 200 OK, com o seguinte corpo de resposta:

```json
[
    {
        "descricao": "O projetor do laboratório não exibe a imagem do computador.",
        "id": 2,
        "prioridade": "alta",
        "solicitante": "Mariana",
        "status": "aberto",
        "titulo": "Projetor sem imagem"
    }
]
```

O primeiro chamado foi removido e os dados do segundo foram preservados.

**Resultado do teste:** Sucesso.

**Evidência do teste:**
![Teste 9 - Listar novamente os chamados](imagens/teste-09-listagem-final.png)

## Teste 10 — Atualizar e excluir um chamado inexistente

**Operações:**

- PUT /chamados/999
- DELETE /chamados/999

JSON enviado na tentativa de atualização:

```json
{
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório está sendo reparada.",
    "solicitante": "Ana",
    "status": "em_andamento",
    "prioridade": "alta"
}
```

**Resultado esperado:** HTTP 404 em ambas as operações, sem alterar os registros existentes.

**Resultado observado:** HTTP 404 nas duas operações, conforme conferência realizada durante os testes, com a mensagem:

```json
{
    "mensagem": "Chamado não encontrado"
}
```

Após as tentativas, foi realizada uma nova listagem dos chamados, que retornou exclusivamente o chamado de ID 2, com todos os seus dados originais preservados.

**Resultado do teste:** Sucesso.

## Correções realizadas durante o desenvolvimento

Durante os testes preliminares da operação PUT, foi identificado um erro HTTP 500 relacionado à implementação da atualização de chamados.

Foi corrigida a sintaxe de acesso ao identificador do dicionário Python, substituindo chamado("id") por chamado["id"].

Após a correção e os demais ajustes da implementação, a operação foi novamente testada pela Swagger UI, retornando HTTP 200 e preservando o identificador do chamado atualizado, conforme registrado no Teste 05.

## Conclusão

Os dez cenários de testes foram percorridos pela Swagger UI, demonstrando o funcionamento das operações do CRUD de chamados em memória.

Os resultados demonstraram o cadastro de múltiplos registros, a consulta por identificador, a atualização individual, a exclusão de chamados e o tratamento de identificadores inexistentes.

A documentação da API foi disponibilizada nos seguintes endereços:

- Swagger UI: /apidocs/
- Especificação JSON: /apispec_1.json

Alguns códigos HTTP não foram registrados individualmente durante a execução, conforme indicado nos respectivos cenários.
