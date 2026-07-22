# Tarefa 02 - Setup do endpoint query com validacao

Implementacao da primeira task de endpoint seguindo padrao TypeScript + Zod + Azure Functions v4.

## Estrutura

- `src/functions/query/index.ts`: registro do endpoint HTTP (`POST /api/query`)
- `src/functions/query/handler.ts`: handler HTTP com validacao e respostas 400/200
- `src/functions/query/validator.ts`: schema Zod do payload
- `src/functions/query/types.ts`: contratos de request/response
- `tests/unit/*.test.ts`: testes unitarios de validador e handler

## Payload esperado

```json
{
  "question": "Frete para 600kg para Manaus?",
  "sessionId": "optional-session",
  "topK": 5
}
```

## Comandos

```powershell
npm install
npm run build
npm run test
```

## Cenarios de teste cobertos

- payload valido com default de `topK`
- `question` ausente/vazia
- body com JSON invalido
- `topK` fora da faixa (`0` e `11`)
- `sessionId` invalido (whitespace)
- contrato completo de erro/sucesso no handler

## Conexao com o cenario 1

- **ADR-0001:** prepara entrada valida para integracao com Azure OpenAI.
- **ADR-0002:** `topK` limitado para apoiar controle de contexto.
- **ADR-0003:** base para regras deterministicas na camada de API.
- **ADR-0004:** robustez de API para transicao do prototipo para implementacao de producao.

