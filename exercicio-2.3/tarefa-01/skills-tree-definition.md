# Definicao da Arvore de Skills

## Principio

A hierarquia segue `Foundation -> Domain -> Artifact`:

- Foundation define regras globais e guardrails.
- Domain define padrao de cada camada tecnica.
- Artifact transforma padrao em receita executavel.

## Relacao entre niveis

- Artifact **depende** de Domain.
- Domain **depende** de Foundation.
- Foundation nao depende dos demais niveis.

## Mapa da arvore

## Padrao de template

Todas as skills seguem o mesmo template base:
- `Contexto`
- `Entrada`
- `Saida`
- `Checklist`

Arquivo de referencia: `skills/skill-template.md`.

### Foundation
- `typescript-conventions.md`
- `error-handling.md`
- `logging-and-observability.md`
- `env-config.md`

### Domain
- `azure-functions-endpoints.md`
- `endpoint-integration-tests.md`
- `react-panel-components.md`
- `endpoint-technical-docs.md`
- `sdd-product-specs.md`

### Artifact
- `create-rag-endpoint.md`
- `create-endpoint-integration-test.md`
- `create-react-response-card.md`
- `create-endpoint-tech-doc.md`
- `create-sdd-spec.md`

