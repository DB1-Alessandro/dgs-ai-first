# Matriz Consolidada de Skills

## Convencoes de papeis e agentes

- **Papeis:** Tech Lead, Dev (Pleno/Senior), QA, Product Specialist, Delivery Manager.
- **Agentes (exemplos):** `Copilot-Dev`, `Copilot-QA`, `Copilot-PS`, `Copilot-TL`, `Copilot-Docs`.

## Skills (todas)

| Skill | Frase-ativacao (descricao) | Quem cria | Quem consome (papel + agentes) | Frequencia | Criticidade (opcional) |
|---|---|---|---|---|---|
| `foundation/typescript-conventions` | "Aplicar convencoes TypeScript strict, sem any e com contratos explicitos para este modulo." | Tech Lead + Dev Senior | Dev/QA/PS + `Copilot-Dev`, `Copilot-QA` | Alta | Obrigatoria |
| `foundation/error-handling` | "Padronizar tratamento de erro com payload deterministico e sem vazar stack trace." | Tech Lead + Dev Senior | Dev/QA + `Copilot-Dev`, `Copilot-QA` | Alta | Obrigatoria |
| `foundation/logging-and-observability` | "Gerar logs estruturados com contexto de request e sem dados sensiveis." | Tech Lead + Dev Senior | Dev/SRE-like operacao + `Copilot-Dev` | Media | Recomendada |
| `foundation/env-config` | "Validar configuracoes de ambiente no startup com fail fast e defaults seguros." | Tech Lead + Dev Senior | Dev + `Copilot-Dev` | Media | Obrigatoria |
| `domain/azure-functions-endpoints` | "Estruturar endpoint Azure Functions v4 com index/handler/validator/types." | Tech Lead + Dev Senior | Dev + `Copilot-Dev` | Alta | Obrigatoria |
| `domain/endpoint-integration-tests` | "Escrever testes de integracao de endpoint cobrindo 200/400/500 e contrato completo." | QA + Dev Senior | QA/Dev + `Copilot-QA`, `Copilot-Dev` | Alta | Obrigatoria |
| `domain/react-panel-components` | "Organizar componente React de painel com props tipadas e estados explicitos." | Dev Senior (frontend) | Dev frontend + `Copilot-Dev` | Media | Recomendada |
| `domain/endpoint-technical-docs` | "Documentar endpoint com ADR e README tecnico de modulo." | Tech Lead + Dev Senior | Tech Lead/Dev/QA/PS + `Copilot-Docs`, `Copilot-TL` | Media | Recomendada |
| `domain/sdd-product-specs` | "Gerar e manter trio SDD (requirements, plan, tasks) com rastreabilidade." | Product Specialist + Tech Lead | PS/TL/Dev/QA + `Copilot-PS`, `Copilot-TL`, `Copilot-Dev` | Alta | Obrigatoria |
| `artifact/create-rag-endpoint` | "Criar endpoint RAG completo com validacao, contrato e resposta com fontes." | Dev Senior (com revisao TL) | Dev + `Copilot-Dev` | Alta | Obrigatoria |
| `artifact/create-endpoint-integration-test` | "Criar arquivo de teste de integracao de endpoint com cenarios criticos." | QA + Dev | QA/Dev + `Copilot-QA`, `Copilot-Dev` | Alta | Obrigatoria |
| `artifact/create-react-response-card` | "Criar card React de resposta com fontes, estado de erro e acao de feedback." | Dev frontend | Dev frontend/QA + `Copilot-Dev`, `Copilot-QA` | Media | Recomendada |
| `artifact/create-endpoint-tech-doc` | "Gerar ADR e README de endpoint com decisoes, payload e exemplos." | Tech Lead + Dev Senior | TL/Dev/PS + `Copilot-Docs`, `Copilot-TL` | Media | Recomendada |
| `artifact/create-sdd-spec` | "Criar spec SDD completa (requirements, plan, tasks) para novo modulo." | Product Specialist + Tech Lead | PS/TL/Dev/QA + `Copilot-PS`, `Copilot-TL`, `Copilot-Dev` | Alta | Obrigatoria |

## Observacoes

- Skills de **Foundation** tem maior reutilizacao transversal e normalmente sao criadas/curadas por TL/Dev Senior.
- Skills de **Domain** tendem a ser co-curadas por TL + especialista da camada (QA para testes, frontend para React, PS para specs).
- Skills de **Artifact** sao as mais acionadas no fluxo diario de entrega e consumo por agentes.

