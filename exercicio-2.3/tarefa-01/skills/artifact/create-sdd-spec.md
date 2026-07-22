# Skill: artifact/create-sdd-spec

## Contexto
- Use esta skill para iniciar um novo modulo com rastreabilidade SDD completa.
- Ela organiza o fluxo requirements -> plan -> tasks.

## Entrada
- Nome do modulo.
- Objetivo funcional e restricoes tecnicas.
- Dependencia: `domain/sdd-product-specs`.

## Saida
- `specs/<modulo>/requirements.md`
- `specs/<modulo>/plan.md`
- `specs/<modulo>/tasks.md`

## Checklist
- [ ] Requisitos verificaveis definidos.
- [ ] Plano tecnico com trade-offs registrado.
- [ ] Tasks atomicas com dependencias criadas.
- [ ] Consistencia entre os 3 arquivos revisada.

