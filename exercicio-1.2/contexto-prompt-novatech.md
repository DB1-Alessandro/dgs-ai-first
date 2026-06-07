# Engenharia de Contexto — Prompt NovaTech

Este documento descreve como compor o contexto do assistente NovaTech em produção, separando partes estáticas e dinâmicas, com prioridade de informação e estimativa de tokens.

## 1) Objetivo da estrutura de contexto

Garantir respostas:
- consistentes com documentação oficial,
- auditáveis por fonte,
- robustas a conflito entre versões,
- seguras contra alucinação quando faltar cobertura.

## 2) O que é estático vs dinâmico

### Contexto estático (vai em toda query)

1. **System prompt base** (`system-prompt-novatech.md`)
   - Identidade, guardrails, política de fontes, formato de resposta, regras anti-alucinação.
   - Mudança rara (governança de produto/risco).

2. **Política de precedência de fontes**
   - Hierarquia: normativo/contratual atual > versão anterior com transição explícita > FAQ informal.
   - Mudança eventual quando nova política entra em vigor.

3. **Contrato de saída (response schema textual)**
   - Blocos: resposta objetiva, base documental, fallback de escalonamento.
   - Mudança rara; importante para observabilidade e QA.

### Contexto dinâmico (muda por query)

1. **Pergunta do atendente**
   - Intent, entidades e objetivo operacional do caso.

2. **Chunks recuperados (RAG)**
   - 3 a 8 chunks com metadados de documento, versão e seção.
   - Principal base factual para a resposta.

3. **Metadados do caso/cliente**
   - Ex.: tier do cliente, peso da carga, região, data de abertura do chamado, tipo de ocorrência.
   - Essencial para aplicar regras condicionais (ex.: transição PROC-042 v1/v2).

4. **Histórico de conversa recente**
   - Apenas turnos necessários para continuidade sem ruído.

## 3) Ordem recomendada de montagem no runtime

A ordem afeta o comportamento do modelo. Recomenda-se:

1. `SYSTEM` (estático): regras globais e guardrails.
2. `POLITICA_DE_PRIORIDADE` (estático): resolução de conflitos.
3. `PERGUNTA_USUARIO` (dinâmico): foco da tarefa atual.
4. `DADOS_CLIENTE` (dinâmico): condicionais de negócio.
5. `CHUNKS_RECUPERADOS` (dinâmico): evidência factual.
6. `HISTORICO_RELEVANTE` (dinâmico): continuidade mínima.
7. `INSTRUCAO_FINAL_DE_RESPOSTA` (estático curto): reforço de citação + fallback.

Racional:
- Regras antes de evidências evitam deriva de estilo/compliance.
- Pergunta e dados de caso antes dos chunks ajudam o modelo a "ler" evidência com intenção correta.
- Chunks perto do final aumentam aderência factual imediata na geração.

## 4) Estimativa de tokens por bloco

> Estimativa aproximada (pt-BR, modelo GPT-like): 1 token ~ 3 a 4 caracteres em média. Valores variam por tokenizer.

| Bloco | Tipo | Faixa estimada |
|---|---|---:|
| System prompt base completo | Estático | 700-1.100 tokens |
| Política de prioridade (resumo) | Estático | 80-150 tokens |
| Contrato de saída (instrução curta) | Estático | 60-120 tokens |
| Pergunta do usuário | Dinâmico | 20-120 tokens |
| Dados do cliente/caso | Dinâmico | 30-180 tokens |
| Chunks recuperados (3 chunks curtos) | Dinâmico | 300-700 tokens |
| Chunks recuperados (5 chunks médios) | Dinâmico | 700-1.400 tokens |
| Histórico recente (2-4 turnos curtos) | Dinâmico | 120-500 tokens |

### Envelope típico por query (cenário deste exercício)

Com 3 chunks simulados (A, B, C):
- Estático total: **~840-1.370 tokens**
- Dinâmico total: **~350-1.000 tokens**
- Total de contexto de entrada: **~1.190-2.370 tokens**

## 5) Estratégia quando estourar orçamento de contexto

Aplicar redução em camadas, nesta ordem:

1. **Podar histórico** para manter só turnos indispensáveis.
2. **Reduzir chunks por relevância** (top-k semântico + reranking).
3. **Compactar chunks longos** mantendo trechos com números, prazos e condições.
4. **Preservar sempre**: system prompt, guardrails, política de precedência e chunk mais relevante.

Nunca remover blocos de segurança (citação de fonte, anti-alucinação, fallback sem cobertura).

## 6) Regras de decisão para conflitos e lacunas

1. **Conflito entre versões (PROC-042 v1 vs v2)**
   - Preferir v2.
   - Usar v1 apenas se houver evidência de caso transitório (data anterior a 01/12/2023).

2. **FAQ vs documento formal**
   - FAQ pode apoiar contexto, mas não define regra crítica isoladamente.
   - Em conflito, documento formal prevalece.

3. **Sem cobertura documental suficiente**
   - Responder explicitamente que não encontrou na documentação recuperada.
   - Recomendar escalonamento para supervisor.
   - Informar dado faltante que permitiria decidir.

## 7) Template de payload (referência de implementação)

```json
{
  "system": "<conteudo de system-prompt-novatech.md>",
  "input": {
    "pergunta_usuario": "...",
    "dados_cliente": {
      "tier": "Gold|Silver|Standard|desconhecido",
      "peso_kg": 0,
      "regiao": "Sul|Sudeste|Centro-Oeste|Nordeste|Norte",
      "data_chamado": "YYYY-MM-DD"
    },
    "chunks_recuperados": [
      {
        "id": "...",
        "documento": "...",
        "versao": "...",
        "secao": "...",
        "texto": "..."
      }
    ],
    "historico_relevante": ["..."]
  }
}
```

## 8) Checklist de qualidade para validação do prompt

- A resposta cita ao menos uma fonte por afirmação crítica.
- Não há números sem evidência em chunk.
- Em lacuna, há mensagem explícita de não cobertura + escalonamento.
- Em conflito, a resposta explica qual fonte prevaleceu.
- Linguagem permanece formal e acessível.

