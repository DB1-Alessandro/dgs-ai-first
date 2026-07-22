# SKILL.md - Foundation: TypeScript Conventions

## Contexto

Esta e a skill Foundation mais importante do projeto porque todas as outras skills (Domain e Artifact) dependem de contratos de tipo consistentes para gerar codigo confiavel. No contexto NovaTech, os endpoints, testes e componentes web sao gerados repetidamente. Sem padrao de TypeScript, o time perde rastreabilidade, aumenta regressao e dificulta code review.

A skill aplica para:
- Azure Functions v4 (API do assistente)
- testes unitarios e de integracao
- componentes React do painel web
- artefatos de documentacao tecnica e specs SDD

## Frase-ativacao (para agente)

"Aplique o padrao TypeScript strict do projeto: sem any, com contratos explicitos, tipos compartilhados em `types.ts`, e imports ESM consistentes."

## Regras prescritivas (DEVE / NAO DEVE)

1. **DEVE** usar tipagem explicita nas fronteiras publicas (handler, service, validator).
2. **DEVE** usar `unknown` para entrada externa (HTTP body, dados de integracao) e fazer narrowing/validacao antes de uso.
3. **DEVE** declarar tipo de retorno em funcoes exportadas.
4. **DEVE** manter contratos compartilhados em `types.ts` por modulo.
5. **DEVE** usar imports ESM compativeis com NodeNext (incluindo sufixo `.js` nos imports locais em runtime).
6. **NAO DEVE** usar `any` ou `as any`.
7. **NAO DEVE** esconder erro de tipo com cast amplo sem validacao.
8. **NAO DEVE** misturar contrato de API com logica de transporte em arquivos nao destinados a isso.

## DO / DON'T (com codigo)

### Regra: entrada externa com `unknown`

**DO**
```ts
export async function queryHandler(request: HttpRequest): Promise<HttpResponseInit> {
  let payload: unknown;
  try {
    payload = await request.json();
  } catch {
    return { status: 400, body: JSON.stringify({ error: "invalid_json" }) };
  }

  const validation = validateQueryInput(payload);
  if (!validation.ok) {
    return { status: 400, body: JSON.stringify({ error: "validation_error", details: validation.errors }) };
  }

  return { status: 200, body: JSON.stringify({ question: validation.data.question }) };
}
```

**DON'T**
```ts
export async function queryHandler(request: any) {
  const payload = await request.json();
  return { status: 200, body: payload.question.toUpperCase() };
}
```

### Regra: contratos compartilhados em `types.ts`

**DO**
```ts
// types.ts
export interface QueryResponseBody {
  answer: string;
  question: string;
  topK: number;
  sources: string[];
}

// handler.ts
function jsonResponse(status: number, body: QueryResponseBody): HttpResponseInit {
  return { status, body: JSON.stringify(body) };
}
```

**DON'T**
```ts
// handler.ts
function jsonResponse(status: number, body: { [key: string]: unknown }) {
  return { status, body: JSON.stringify(body) };
}
```

### Regra: imports ESM consistentes

**DO**
```ts
import { validateQueryInput } from "./validator.js";
import type { QueryResponseBody } from "./types.js";
```

**DON'T**
```ts
import { validateQueryInput } from "./validator";
const types = require("./types");
```

## Anti-padroes que DEVEM ser bloqueados em review

1. `as any` para passar em compilacao sem corrigir o contrato real.
2. `request: any` em handlers/servicos.
3. Retorno de endpoint sem tipo e sem contrato padrao de erro/sucesso.
4. Cast cego de `JSON.parse` sem validacao previa.
5. Uso de `require` dinamico em projeto ESM NodeNext.
6. Tipos inline gigantes repetidos em varios arquivos (duplicacao de contrato).

## Checklist de aceite da skill

- [ ] Projeto compila com TypeScript strict.
- [ ] Nao existe `any`/`as any` no modulo novo.
- [ ] Funcoes exportadas tem tipo de retorno explicito.
- [ ] Entradas externas passam por validacao antes de uso.
- [ ] Contratos compartilhados estao em `types.ts`.
- [ ] Imports locais usam padrao ESM compativel com NodeNext.

## Evidencia de iteracao com Copilot

### Prompt inicial (v1)
"Crie a skill Foundation mais importante do projeto com regras de TypeScript e exemplos praticos."

### Resultado v1 (resumo)
- Trazia contexto e regras gerais.
- Tinha exemplos, mas sem estrutura unica alinhada com as demais skills.
- Nao trazia bloco formal de evidencia de iteracao.

### Prompt de refinamento (v2)
"Refinar para formato prescritivo e incluir evidencias explicitas de iteracao (prompts, v1->v2, mudancas aplicadas), mantendo DO/DON'T e anti-padroes."

### Mudancas aplicadas no v2
- Regras reescritas em formato DEVE/NAO DEVE.
- Exemplos DO/DON'T reorganizados por regra com codigo TypeScript.
- Anti-padroes explicitados para bloqueio em code review.
- Inclusao desta secao de evidencia para rastreabilidade do ciclo de melhoria.

