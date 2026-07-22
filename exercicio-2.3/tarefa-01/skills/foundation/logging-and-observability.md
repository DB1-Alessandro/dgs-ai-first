# Skill: foundation/logging-and-observability

## Contexto
- Use esta skill para tornar execucao e falhas auditaveis no ambiente local e em nuvem.
- Ela padroniza diagnostico sem comprometer seguranca de dados.

## Entrada
- Operacao/endpoint alvo para instrumentacao.
- Campos minimos de contexto (ex.: requestId, rota, status).
- Dependencia implicita: `foundation/error-handling`.

## Saida
- Logs estruturados com nivel adequado (`info`, `error`).
- Contexto suficiente para rastrear fluxo e erro.
- Ausencia de segredos/PII em logs.

## Checklist
- [ ] Fluxo principal gera log de inicio/fim.
- [ ] Falhas geram log com contexto tecnico.
- [ ] Nao ha token/segredo/PII nos logs.
- [ ] Campos de correlacao (requestId/rota) estao presentes.

