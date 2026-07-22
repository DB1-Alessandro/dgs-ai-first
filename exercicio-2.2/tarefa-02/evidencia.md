# Evidencia da implementacao - tarefa 02

Base usada: `spec.md` e `exercicio-2.2/tarefa-01/tasks.md`.

## Task implementada
Primeira task de implementacao de endpoint: setup do endpoint `query` com validacao de input, usando TypeScript + Zod + Azure Functions v4.

## Arquivos criados
- `exercicio-2.2/tarefa-02/package.json`
- `exercicio-2.2/tarefa-02/tsconfig.json`
- `exercicio-2.2/tarefa-02/host.json`
- `exercicio-2.2/tarefa-02/vitest.config.ts`
- `exercicio-2.2/tarefa-02/src/functions/query/index.ts`
- `exercicio-2.2/tarefa-02/src/functions/query/handler.ts`
- `exercicio-2.2/tarefa-02/src/functions/query/validator.ts`
- `exercicio-2.2/tarefa-02/src/functions/query/types.ts`
- `exercicio-2.2/tarefa-02/tests/unit/query-validator.test.ts`
- `exercicio-2.2/tarefa-02/tests/unit/query-handler.test.ts`
- `exercicio-2.2/tarefa-02/README.md`

## Comportamento do endpoint
- Rota: `POST /api/query`
- Entrada esperada:
  - `question` (obrigatorio, string nao vazia)
  - `sessionId` (opcional)
  - `topK` (opcional, inteiro 1..10, default 5)
- Retornos:
  - `400` para JSON invalido
  - `400` para erro de validacao do schema
  - `200` para payload valido, com resposta stub de setup concluido

## Verificacao executada
Comandos rodados no projeto `exercicio-2.2/tarefa-02`:

```powershell
npm run build
npm run test
```

Resultado:
- Build TypeScript: OK
- Testes: 2 arquivos, 8 testes, todos aprovados

## Iteracao explicita com Copilot (v1 -> v2)

- **v1 gerado:** endpoint com validacao basica de `question`, default de `topK` e dois testes (input invalido e input valido).
- **Analise critica manual:** cobertura insuficiente para review robusto; faltavam cenarios de `invalid_json`, limites de `topK`, `sessionId` invalido e assert do contrato completo de erro.
- **v2 refinado:** testes expandidos para cenarios de erro/limite e assercoes de contrato (`status`, `headers`, `error`, `message`, `details`).
- **Resultado final:** build e testes passando apos o refinamento.

## Conexao com cenario 1 (ADRs relevantes)

- **ADR-0001 (modelo LLM):** endpoint foi preparado para receber `question` de forma valida e consistente antes da chamada ao modelo, reduzindo erro operacional na integracao com Azure OpenAI.
- **ADR-0002 (estrategia de contexto):** campo `topK` com default e limites ajuda a controlar volume de contexto e prepara o endpoint para aplicar budget de contexto de forma previsivel.
- **ADR-0003 (documentos contraditorios):** contrato de entrada validado e respostas de erro deterministicas facilitam aplicacao futura de regras de vigencia sem comportamento ambiguo na camada HTTP.
- **ADR-0004 (aprendizado do prototipo):** validação e testes unitarios reforcam robustez da etapa de API para evitar regressao ao migrar do prototipo para base de producao.

