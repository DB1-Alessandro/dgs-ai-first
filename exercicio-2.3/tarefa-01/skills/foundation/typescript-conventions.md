# Skill: foundation/typescript-conventions

## Contexto
- Use esta skill em qualquer modulo TypeScript (API, testes, web).
- Ela garante consistencia de tipos entre Foundation, Domain e Artifact.

## Entrada
- Escopo do modulo a ser criado/alterado.
- `tsconfig` em modo `strict`.
- Dependencia implicita: `foundation/error-handling` para contratos de erro.

## Saida
- Codigo sem `any`, com `unknown` em fronteiras externas.
- Contratos compartilhados em `types.ts`.
- Imports ESM compativeis com NodeNext (`.js` em import local).

## Checklist
- [ ] Nao existe `any` ou `as any`.
- [ ] Funcoes exportadas possuem tipo de retorno.
- [ ] Entradas externas passam por narrowing/validacao.
- [ ] Contratos reutilizaveis foram centralizados em `types.ts`.

