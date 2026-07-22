# Skill: artifact/create-rag-endpoint

## Contexto
- Use esta skill quando precisar criar um endpoint RAG novo no backend.
- Ela aplica o padrao de endpoint, validacao e contrato da API.

## Entrada
- Nome do modulo endpoint.
- Contrato de request/response.
- Parametros de retrieval (ex.: `topK`).
- Dependencias: `domain/azure-functions-endpoints` e skills Foundation.

## Saida
- `src/functions/<modulo>/index.ts`
- `src/functions/<modulo>/handler.ts`
- `src/functions/<modulo>/validator.ts`
- `src/functions/<modulo>/types.ts`

## Checklist
- [ ] Schema de input implementado com Zod.
- [ ] Endpoint registrado no `app.http`.
- [ ] Erros 400/500 padronizados.
- [ ] Resposta inclui estrutura de `sources`.

