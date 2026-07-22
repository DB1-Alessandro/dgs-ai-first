# Arvore de Skills - Exercicio 2.3 / Tarefa 01

Base: `spec2.md`, `spec.md` e `anexo-c-estrutura-repositorio.md`.

Esta entrega define uma arvore de skills no formato Foundation -> Domain -> Artifact para padronizar geracao de artefatos repetitivos no projeto NovaTech Assistant.

## Estrutura

- `skills/foundation/`: convencoes globais de codigo e arquitetura.
- `skills/domain/`: padroes por camada (endpoint, testes, web, docs, specs).
- `skills/artifact/`: receitas praticas para gerar artefatos especificos.

## Artefatos repetitivos cobertos

1. Endpoint Azure Functions com padrao RAG.
2. Teste de integracao para endpoint.
3. Componente React para painel web.
4. Documentacao tecnica de endpoint (ADR + README de modulo).
5. Spec SDD (requirements/plan/tasks).

## Observacao

Os arquivos desta tarefa estao em formato `.md` prescritivo para serem consumidos por agentes e por desenvolvedores.

## Template unico adotado

Todas as skills foram padronizadas com os mesmos blocos:
- `Contexto`
- `Entrada`
- `Saida`
- `Checklist`

Template de referencia: `exercicio-2.3/tarefa-01/skills/skill-template.md`.

