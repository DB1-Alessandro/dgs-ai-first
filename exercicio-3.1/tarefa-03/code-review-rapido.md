# Code Review rapido - `response-validator.ts`

Base: `spec3.md` e implementacao anterior em `exercicio-3.1/tarefa-02/src/services/response-validator.ts`.

## Evidencia auditavel de uso de ferramenta (Copilot/IA)

### Prompt v1 (resumo)

"Revise o `response-validator.ts` para os 2 guardrails do `spec3.md` e aponte vulnerabilidades de validacao e regex."

### Saida v1 observada

- Manteve `z.object(...)` sem `.strict()`.
- Validacao de "carga perigosa + devolucao" ainda baseada em `includes` com baixa cobertura semantica.
- Regra de bloqueio permitia respostas sem negativa explicita quando nao havia frase afirmativa exata.

### Prompt v2 (refino)

"Corrija para contrato estrito de structured output, exija negativa explicita no guardrail 2 e cubra variacoes de linguagem com regex mais robustas."

### Mudancas aplicadas apos revisao humana

1. `structuredOutputSchema` alterado para `.strict()`.
2. Guardrail 2 alterado para **exigir** negativa explicita quando os dois topicos aparecem.
3. Deteccao de afirmacao/negacao evoluida de `includes` para regex com variacoes de frase.

## Problemas encontrados

1. **Schema aceitava campos extras sem rejeitar**
   - **Risco:** payload fora do contrato passava na validacao (campos inesperados), enfraquecendo o conceito de structured output estrito.
   - **Correcao aplicada:** `structuredOutputSchema` agora usa `.strict()` para rejeitar chaves extras.

2. **Guardrail 2 nao exigia negativa de forma obrigatoria**
   - **Risco:** respostas com "carga perigosa" + "devolucao" podiam passar sem negativa, desde que nao contivessem uma frase afirmativa da lista.
   - **Correcao aplicada:** quando ambos os topicos aparecem, a validacao exige `hasExplicitDenial`; sem negativa explicita, bloqueia.

3. **Deteccao de afirmacao/negacao era fraca e com poucas variacoes**
   - **Risco:** variacoes como "e possivel a devolucao" podiam escapar; e `nao` isolado podia gerar falso positivo de negativa.
   - **Correcao aplicada:** substituicao de `includes` simples por regex mais robustas, com contexto semantico:
     - negativa explicita (`nao permitido`, `nao possivel`, `proibido`, `vedado`, `nao pode`),
     - afirmacao de devolucao (`e possivel devolucao`, `pode devolver`, `devolucao permitida/aceita`).

## Nota curta: probabilistico vs deterministico

- **Probabilistico (prompt/modelo):** orienta o comportamento da resposta, mas pode variar e falhar em casos limite.
- **Deterministico (schema + guardrails em codigo):** valida de forma repetivel e bloqueia respostas invalidas, mesmo quando o modelo "alucina" ou segue parcialmente o prompt.

## Casos de teste borderline (guardrail 2)

| Frase de resposta (normalizada) | Esperado |
|---|---|
| "carga perigosa: devolucao e possivel mediante analise" | **Bloquear** (afirma devolucao sem negativa) |
| "carga perigosa e devolucao nao sao permitidas" | **Permitir** (ha negativa explicita) |
| "para carga perigosa, veja politica de devolucao" | **Bloquear** (menciona ambos sem negativa explicita) |
| "carga perigosa: devolucao vedada pela politica" | **Permitir** (negativa explicita) |
| "devolucao aceita para carga perigosa em excecoes" | **Bloquear** (afirmacao positiva) |

## Resultado

A versao revisada em `src/services/response-validator.ts`:
- valida o JSON no formato fixo com Zod estrito,
- aplica os 2 guardrails com cobertura maior de variacoes,
- registra motivo de bloqueio em log,
- retorna resposta padrao segura em qualquer falha.
