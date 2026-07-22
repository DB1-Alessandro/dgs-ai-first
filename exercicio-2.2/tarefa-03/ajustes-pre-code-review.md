# Ajustes antes de um code review real

Base: `spec.md`, `plan.md`, `exercicio-2.2/tarefa-01/tasks.md` e implementacao em `exercicio-2.2/tarefa-02`.

## Achados prioritarios

### 1) Desalinhamento entre escopo da lista de tasks e implementacao entregue (Alta)
- **Evidencia:** `exercicio-2.2/tarefa-01/tasks.md:1-7` define objetivo de MCP servers, enquanto o codigo entregue em `exercicio-2.2/tarefa-02/src/functions/query/` trata de endpoint HTTP com validacao.
- **Risco para review:** o reviewer pode reprovar por "escopo errado", mesmo com codigo tecnicamente correto.
- **Ajuste recomendado:** alinhar artefatos de planejamento com o que foi implementado (ou atualizar `tasks.md` para endpoint, ou mover a implementacao para o exercicio correspondente a MCP).

### 2) Cobertura de testes ainda insuficiente para um review robusto (Alta)
- **Evidencia:**
  - `exercicio-2.2/tarefa-02/tests/unit/query-handler.test.ts:12-28` cobre apenas "question ausente" e "payload valido".
  - `exercicio-2.2/tarefa-02/tests/unit/query-validator.test.ts:5-21` cobre apenas default `topK` e string vazia.
- **Risco para review:** ficam sem protecao cenarios importantes de regressao (JSON invalido, limites de `topK`, `sessionId` invalido, contrato completo de erro).
- **Ajuste recomendado:** adicionar testes para:
  - body nao JSON (esperado `invalid_json`),
  - `topK` abaixo de 1 e acima de 10,
  - `sessionId` vazio,
  - validacao do payload completo de erro/sucesso (nao apenas `contains`).

### 3) Higiene de repositorio para PR ainda incompleta (Media)
- **Evidencia:** pasta `exercicio-2.2/tarefa-02/` contem artefatos gerados localmente (`node_modules/` e `dist/`).
- **Risco para review:** PR poluido com arquivos gerados, diff grande e ruido para revisao.
- **Ajuste recomendado:** incluir `.gitignore` local do projeto (ou raiz) para ignorar `node_modules/`, `dist/`, arquivos de cache/log e manter apenas codigo-fonte + testes + docs.

## Checklist rapido antes de abrir review

- [ ] Alinhar escopo entre planejamento e implementacao.
- [ ] Aumentar cobertura de testes para cenarios de erro e limites.
- [ ] Garantir higiene de repositorio (sem artefatos gerados no diff).
- [ ] Revisar mensagens/contratos de erro para consistencia de API.

