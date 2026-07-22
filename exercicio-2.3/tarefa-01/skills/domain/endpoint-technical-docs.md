# Skill: domain/endpoint-technical-docs

## Contexto
- Use esta skill para documentar decisoes tecnicas e operacao de endpoints.
- Ela facilita onboarding e auditoria de decisoes.

## Entrada
- Nome do endpoint/modulo.
- Decisoes tecnicas e trade-offs.
- Dependencias: `foundation/error-handling`, `foundation/typescript-conventions`.

## Saida
- ADR em `docs/adr/NNNN-*.md`.
- README tecnico em `src/functions/<modulo>/README.md`.
- Exemplos de payload e erros documentados.

## Checklist
- [ ] ADR com contexto, decisao e consequencias.
- [ ] README com rota, payload e erros.
- [ ] Relacao com objetivo de negocio explicita.
- [ ] Referencias cruzadas entre ADR e modulo.

