# Response Validator - Structured Output + Guardrails

Base: `spec3.md` e documentos `.md` do projeto.

## Objetivo

Implementar um validador que:
1. valida o structured output com Zod (`answer`, `source_document`, `confidence_score`),
2. aplica os 2 guardrails de seguranca de conteudo,
3. em qualquer falha registra o motivo em log e retorna resposta padrao segura.

## Arquivo implementado

- `src/services/response-validator.ts`

## Comportamento implementado

### 1) Validacao de schema (formato)

Schema Zod:

```ts
z.object({
  answer: z.string().trim().min(1),
  source_document: z.string().trim().min(1),
  confidence_score: z.number().min(0).max(1)
});
```

Se falhar (`safeParse` com erro):
- faz log com `guardrail: "schema"` e lista de issues,
- retorna `FALLBACK_SAFE_RESPONSE`.

### 2) Guardrail de `source_document`

Regra: toda resposta deve conter `source_document`.

Se ausente ou vazio:
- faz log com `guardrail: "source_document_required"`,
- retorna `FALLBACK_SAFE_RESPONSE`.

### 3) Guardrail de carga perigosa + devolucao

Regra: se a resposta mencionar "carga perigosa" e "devolucao", deve conter negativa.

Se detectar afirmacao de possibilidade de devolucao sem negativa:
- faz log com `guardrail: "dangerous_goods_return_denial_required"`,
- retorna `FALLBACK_SAFE_RESPONSE`.

## Resposta padrao segura

```ts
{
  answer: "Nao consegui validar esta resposta com seguranca...",
  source_document: "POL-001-politica-devolucao.md",
  confidence_score: 0
}
```

## Observacao

A validacao de formato ocorre antes dos guardrails de conteudo, conforme `spec3.md`.

