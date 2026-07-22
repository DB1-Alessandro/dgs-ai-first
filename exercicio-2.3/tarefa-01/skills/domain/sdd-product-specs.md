# Skill: domain/sdd-product-specs

## Contexto
- Use esta skill para manter rastreabilidade entre requisito, plano e implementacao.
- Ela e a base de planejamento continuo do modulo.

## Entrada
- Objetivo funcional do modulo.
- Restricoes tecnicas e nao funcionais.
- Dependencias: skills Foundation e contexto de dominio.

## Saida
- `specs/<modulo>/requirements.md` verificavel.
- `specs/<modulo>/plan.md` com estrategia e trade-offs.
- `specs/<modulo>/tasks.md` atomico com dependencias.

## Checklist
- [ ] `requirements.md` com criterios verificaveis.
- [ ] `plan.md` com decisoes tecnicas claras.
- [ ] `tasks.md` com IDs, dependencias e aceite.
- [ ] Rastreabilidade plan -> task -> codigo confirmada.

