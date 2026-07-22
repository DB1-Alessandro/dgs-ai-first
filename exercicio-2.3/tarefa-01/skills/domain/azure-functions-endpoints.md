# Skill: domain/azure-functions-endpoints

## Contexto
- Use esta skill para criar endpoints HTTP no padrao Azure Functions v4.
- Ela garante consistencia estrutural entre modulos da API.

## Entrada
- Nome do modulo de endpoint.
- Contrato de entrada/saida esperado.
- Dependencias: `foundation/typescript-conventions`, `foundation/error-handling`.

## Saida
- `src/functions/<modulo>/index.ts` com `app.http(...)`.
- `src/functions/<modulo>/handler.ts`, `validator.ts` e `types.ts`.
- Fluxo com validacao de entrada antes da logica de negocio.

## Checklist
- [ ] Endpoint registrado no `app.http`.
- [ ] Validacao separada em `validator.ts`.
- [ ] Contratos em `types.ts`.
- [ ] Erros seguem padrao deterministico.

