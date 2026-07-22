# Skill: artifact/create-endpoint-tech-doc

## Contexto
- Use esta skill para gerar documentacao tecnica padrao de endpoint.
- Ela cria consistencia entre ADR e README de modulo.

## Entrada
- Nome do endpoint.
- Decisoes tecnicas e alternativas consideradas.
- Dependencia: `domain/endpoint-technical-docs`.

## Saida
- `docs/adr/NNNN-<titulo>.md`
- `src/functions/<modulo>/README.md`

## Checklist
- [ ] ADR com contexto, decisao e consequencias.
- [ ] README com rota, payload e erros.
- [ ] Exemplos de request/response documentados.
- [ ] ADR referenciado no README do modulo.

