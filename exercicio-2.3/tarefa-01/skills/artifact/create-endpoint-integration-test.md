# Skill: artifact/create-endpoint-integration-test

## Contexto
- Use esta skill para gerar o teste de integracao padrao de um endpoint.
- Ela padroniza cobertura minima para evitar regressao de contrato.

## Entrada
- Endpoint alvo.
- Contrato de request/response.
- Dependencias: `domain/endpoint-integration-tests` e `foundation/error-handling`.

## Saida
- `tests/integration/<endpoint>.test.ts`

## Checklist
- [ ] Cenario 200 implementado.
- [ ] Cenario 400 implementado.
- [ ] Cenario 500 implementado.
- [ ] Contrato completo de resposta validado.

