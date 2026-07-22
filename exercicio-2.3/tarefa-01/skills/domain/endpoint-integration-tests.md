# Skill: domain/endpoint-integration-tests

## Contexto
- Use esta skill para padronizar testes de integracao de endpoints HTTP.
- Ela reduz regressao de contrato e aumenta confianca em release.

## Entrada
- Endpoint alvo e contrato de request/response.
- Cenarios criticos de negocio (200, 400, 500).
- Dependencias: `foundation/error-handling` e `foundation/typescript-conventions`.

## Saida
- Arquivo em `tests/integration/<endpoint>.test.ts`.
- Cenarios cobrindo caminho feliz, validacao e falha interna.
- Assercoes completas de `status`, `headers` e `body`.

## Checklist
- [ ] Teste 200 implementado.
- [ ] Teste 400 implementado.
- [ ] Teste 500 implementado.
- [ ] Contrato completo de resposta validado.

