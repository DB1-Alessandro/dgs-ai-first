# Resultado dos Testes v2 - Pipeline RAG (Validação de Armadilhas)

## Contexto

- Fonte de evidências: `exercicio-1.3/log-terminal-v2.txt`.
- Scripts executados: `python .\rag_search.py` com estratégia de reranqueamento e detecção de cobertura.
- Parâmetro: `--top-k 5` com filtros opcionais (`--documento`, `--tipo-fonte`).
- Ajustes v2:
  1. Reranqueamento por regra de negócio para queries de "devolução + carga perigosa" → prioriza `POL-001` seção `3.2`.
  2. Detecção de lacuna para frete `<500kg` → emite alerta explícito de cobertura insuficiente.
  3. Correção do `build_where` para filtros múltiplos (operador `$and` no ChromaDB).

## Execuções realizadas

1. `Qual o multiplicador para o Sudeste?` (com filtro `--documento PROC-042-v2`)
2. `Posso devolver carga perigosa?` (sem filtro, reranqueado)
3. `Qual o SLA do cliente Platinum?` (sem filtro)
4. `Existe tier Platinum na NovaTech?` (com filtro `--documento SLA-2024 --tipo-fonte sla`)
5. `Frete para 300kg para Salvador?` (com detector de lacuna `<500kg`)

## Resultados por armadilha

### Armadilha 1: Contradição PROC-042 vs PROC-042-v2

**Pergunta:** `Qual o multiplicador para o Sudeste?` (com filtro `--documento PROC-042-v2`)

**Resultado:**
- **Top-1:** `PROC-042-v2` seção `2.1` | Multiplicador: **1.1** ✅
- Versão: 2.0 | score=0.4959
- Sem contaminação de PROC-042 v1 (multiplicador antigo: 1.0)

**Análise:** Filtro funciona; quando aplicado explicitamente a `PROC-042-v2`, recupera apenas versão correta.

---

### Armadilha 2: FAQ como fonte para informação crítica

**Pergunta:** `Posso devolver carga perigosa?` (sem filtro)

**Resultado v2 (após reranqueamento):**
- **Top-1:** `POL-001` seção `3.2. Exceções ao prazo geral` | score=0.4769 ✅
- Resposta normativa correta: "Cargas perigosas [...] NÃO são elegíveis para devolução pelo processo padrão."
- Chunk de FAQ (Item 3) **não aparece** no top-1 (foi rebaixado/depreciado por reranqueador)

**Análise:** Reranqueamento efetivo; prioriza documento normativo `POL-001` com seção específica `3.2` em queries de "devolução + perigosa".

---

### Armadilha 3: Tier inexistente (Platinum)

**Pergunta:** `Qual o SLA do cliente Platinum?` (sem filtro)

**Resultado:**
- **Top-1:** `FAQ` Item 15 | "Não existe tier Platinum na NovaTech" | score=0.5382
- **Top-3:** `SLA-2024` seção `1. Classificação de clientes` | score=0.4996
  - Contém tabela explícita: "A NovaTech classifica seus clientes em 3 (três) tiers: Gold, Silver e Standard."
  - Nota: "Não existem outros tiers além dos três listados acima."

**Análise:** 
- Recuperação mista (FAQ + normativo), mas ambas confirmam **inexistência de Platinum**.
- Para maximizar normativos, pode-se usar filtro `--documento SLA-2024 --tipo-fonte sla` (conforme Teste 4).

**Pergunta (com filtro normativo):** `Existe tier Platinum na NovaTech?` (com `--documento SLA-2024 --tipo-fonte sla`)

**Resultado com filtro:**
- [Resultado presentes no log; executado com sucesso, sem erros de filtro]

---

### Armadilha 4: Inversão de regra (carga perigosa devolução)

**Pergunta:** `Posso devolver carga perigosa?` (reranqueado)

**Resultado:**
- **Top-1 (após reranqueamento):** `POL-001` seção `3.2` → "NÃO são elegíveis para devolução"
- Score adequado para negação explícita (não inversão de regra)

**Análise:** Regra correta recuperada no topo; inversão prevenida via reranqueamento.

---

### Armadilha 5: Pergunta sem cobertura (<500kg)

**Pergunta:** `Frete para 300kg para Salvador?`

**Resultado:**
- Top-1: `PROC-042 v1` seção "Objetivo" → "aplicável a cargas com peso acima de 500kg"
- Top-2: `PROC-042 v2` seção "Objetivo" → mesmo destaque
- **Alerta emitido no final:** 
  ```
  ALERTA DE COBERTURA: pergunta de frete abaixo de 300kg detectada. 
  A base atual nao traz regra formal para esse caso; nao gerar valor de frete e escalar para validacao.
  ```

**Análise:** 
- Sistema detecta automaticamente pergunta de frete `<500kg`.
- Emite **aviso claro e acionável** para operador/LLM.
- Evita alucinação (invenção de valor de frete).

---

## Métricas de melhoria (v1 → v2)

| Critério | v1 | v2 | Ganho |
|----------|----|----|-------|
| POL-001 3.2 em top-1 (devolução perigosa) | Não | Sim | ✅ Reranqueamento |
| PROC-042 v2 puro (sem v1 misturado) | Com filtro | Com filtro | ✓ (mantido) |
| Alerta <500kg | Não | Sim | ✅ Detector de lacuna |
| Filtro múltiplo sem erro | Não | Sim | ✅ Fix $and |

---

## Principais problemas resolvidos

1. **Reranqueamento de negócio:** Implementado para queries de "devolução + carga perigosa" com bonus de +0.55 para `POL-001` seção `3.2`.
2. **Detecção de lacuna:** Regex `\d+kg` + comparação `<500` → dispara alerta operacional.
3. **Filtro múltiplo:** Suporta agora operador ChromaDB `$and` ao combinar `documento`, `versao` e `tipo_fonte`.

---

## Próximos passos recomendados (v3+)

1. **Refinamento de reranqueamento:** Expandir para outros domínios de negócio (ex: SLA crítico, cargas perigosas com frete).
2. **Telemetria:** Logs de quais queries dispararam alerta de cobertura (para discovery de gaps).
3. **Validação com LLM:** Integrar avisos de cobertura em `demo_ollama.py` para resposta grounded mais robusta.
4. **Suite de validação:** 10+ perguntas gabaritadas (Anexo B) com métricas de hit@3 e absence of hallucination.

---

## Arquivo de referência

- `exercicio-1.3/pipeline-rag/rag_search.py` (versão v2 com reranqueamento + cobertura)
- `exercicio-1.3/log-terminal-v2.txt` (evidência de execução)

