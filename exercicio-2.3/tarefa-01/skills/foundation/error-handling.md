# Skill: foundation/error-handling

## Contexto
- Use esta skill para padronizar respostas de erro em endpoints e servicos.
- Ela reduz comportamento ambiguo e facilita code review e troubleshooting.

## Entrada
- Contrato de entrada/saida do endpoint ou servico.
- Lista de erros esperados de validacao e operacao.
- Dependencia implicita: `foundation/typescript-conventions`.

## Saida
- Contrato de erro deterministico (`error`, `message`, `details` quando houver).
- Distincao clara entre erros de validacao (4xx) e falhas internas (5xx).
- Testes cobrindo os cenarios de erro principais.

## Checklist
- [ ] Erro de validacao retorna 400 com payload consistente.
- [ ] Erro interno nao vaza stack trace para cliente.
- [ ] Mensagens de erro seguem padrao unico no modulo.
- [ ] Cenarios de erro foram cobertos em testes.

