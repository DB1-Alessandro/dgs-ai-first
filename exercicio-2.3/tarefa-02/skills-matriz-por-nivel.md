# Matriz de Skills por Nivel

## Foundation

| Skill | Frase-ativacao | Quem cria | Quem consome | Frequencia | Criticidade (opcional) |
|---|---|---|---|---|---|
| `typescript-conventions` | "Aplicar padrao TypeScript strict e contratos explicitos neste artefato." | Tech Lead + Dev Senior | Dev/QA + `Copilot-Dev`, `Copilot-QA` | Alta | Obrigatoria |
| `error-handling` | "Padronizar erros de API com contrato consistente e seguro." | Tech Lead + Dev Senior | Dev/QA + `Copilot-Dev`, `Copilot-QA` | Alta | Obrigatoria |
| `logging-and-observability` | "Incluir logs estruturados de request e erro sem dados sensiveis." | Tech Lead + Dev Senior | Dev + `Copilot-Dev` | Media | Recomendada |
| `env-config` | "Configurar env vars com validacao e fail fast no startup." | Tech Lead + Dev Senior | Dev + `Copilot-Dev` | Media | Obrigatoria |

## Domain

| Skill | Frase-ativacao | Quem cria | Quem consome | Frequencia | Criticidade (opcional) |
|---|---|---|---|---|---|
| `azure-functions-endpoints` | "Estruturar endpoint Azure Functions v4 com separacao index/handler/validator/types." | Tech Lead + Dev Senior | Dev + `Copilot-Dev` | Alta | Obrigatoria |
| `endpoint-integration-tests` | "Escrever testes de integracao de endpoint cobrindo sucesso, validacao e falha interna." | QA + Dev Senior | QA/Dev + `Copilot-QA`, `Copilot-Dev` | Alta | Obrigatoria |
| `react-panel-components` | "Criar componente React do painel com props tipadas e estados explicitos." | Dev frontend Senior | Dev frontend + `Copilot-Dev` | Media | Recomendada |
| `endpoint-technical-docs` | "Documentar endpoint em ADR e README tecnico de modulo." | Tech Lead + Dev Senior | TL/Dev/PS + `Copilot-Docs`, `Copilot-TL` | Media | Recomendada |
| `sdd-product-specs` | "Manter requirements/plan/tasks consistentes e rastreaveis." | Product Specialist + Tech Lead | PS/TL/Dev/QA + `Copilot-PS`, `Copilot-TL` | Alta | Obrigatoria |

## Artifact

| Skill | Frase-ativacao | Quem cria | Quem consome | Frequencia | Criticidade (opcional) |
|---|---|---|---|---|---|
| `create-rag-endpoint` | "Gerar endpoint RAG com validacao e resposta com fontes." | Dev Senior (revisao TL) | Dev + `Copilot-Dev` | Alta | Obrigatoria |
| `create-endpoint-integration-test` | "Gerar teste de integracao para endpoint com contrato completo de resposta." | QA + Dev | QA/Dev + `Copilot-QA`, `Copilot-Dev` | Alta | Obrigatoria |
| `create-react-response-card` | "Gerar card React de resposta com estados e feedback." | Dev frontend | Dev frontend + `Copilot-Dev` | Media | Recomendada |
| `create-endpoint-tech-doc` | "Gerar ADR + README de endpoint com decisoes e exemplos." | Tech Lead + Dev Senior | TL/Dev/PS + `Copilot-Docs`, `Copilot-TL` | Media | Recomendada |
| `create-sdd-spec` | "Gerar spec SDD completa para novo modulo." | Product Specialist + Tech Lead | PS/TL/Dev/QA + `Copilot-PS`, `Copilot-TL`, `Copilot-Dev` | Alta | Obrigatoria |

