# Skill: foundation/env-config

## Contexto
- Use esta skill para controlar configuracao de ambiente de forma segura e previsivel.
- Ela evita falhas tardias por env var ausente ou valor invalido.

## Entrada
- Lista de env vars necessarias para o modulo.
- Definicao do que e obrigatorio e do que pode ter default.
- Dependencia implicita: `foundation/typescript-conventions`.

## Saida
- Contrato de configuracao validado no startup (fail fast).
- Defaults apenas para campos nao criticos.
- Documentacao de variaveis e regras de seguranca.

## Checklist
- [ ] Variaveis obrigatorias foram explicitadas.
- [ ] Validacao de env foi implementada.
- [ ] Defaults nao mascaram erro critico.
- [ ] Segredos nao estao versionados.

