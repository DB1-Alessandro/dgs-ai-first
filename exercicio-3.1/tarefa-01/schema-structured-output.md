# Schema Zod do Structured Output

Baseado em `spec3.md`, o structured output deve seguir o formato fixo:

```json
{
  "answer": "string",
  "source_document": "string",
  "confidence_score": 0.0
}
```

## Definicao do schema

Arquivo: `src/services/response-validator.ts`

```ts
export const structuredOutputSchema = z.object({
  answer: z.string().trim().min(1),
  source_document: z.string().trim().min(1),
  confidence_score: z.number().min(0).max(1)
});
```

## Regras aplicadas

- `answer`: obrigatorio, texto nao vazio.
- `source_document`: obrigatorio, texto nao vazio.
- `confidence_score`: obrigatorio, numero entre `0` e `1`.

Se o payload nao bater com o schema, deve ser rejeitado antes da validacao de guardrails de conteudo.

