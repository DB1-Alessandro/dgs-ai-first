# Respostas v1 - Extracao da conversa

## Interacao 1
**Usuario:** Qual o prazo de devolucao para carga perigosa?

**Assistente:**
- Para carga perigosa, nao ha prazo de devolucao no processo padrao, porque essa categoria nao e elegivel a devolucao padrao.
- Nesses casos, a orientacao e encaminhar para Gestao de Riscos (ramal 4500) para tratamento individual.
- O prazo de 7 dias uteis vale para o prazo geral de devolucao, mas nao se aplica as excecoes (como carga perigosa).
- Fontes: `POL-001-politica-devolucao.md` (secao 3.1 e 3.2).

## Interacao 2
**Usuario:** Meu cliente e Gold, qual o SLA de resolucao?

**Assistente:**
- SLA de resolucao (chamados gerais): ate 24h uteis.
- SLA de resolucao (incidentes criticos): ate 4h.
- Fonte: `SLA-2024-tabela-sla-clientes.md` (secao 2, versao 2024.1).

## Interacao 3
**Usuario:** Quanto custa o frete para 600kg para Manaus?

**Assistente:**
- Para 600kg, o fator de peso e 1.0.
- Para Manaus (regiao Norte), o multiplicador e 1.8 na `PROC-042-v2-frete-especial-revisado.md` (chamados a partir de 01/12/2023) e 1.6 na `PROC-042-frete-especial-v1.md` (chamados antes de 01/12/2023 em transicao).
- Formula:
  - v2: `Valor do frete = Valor base x 1.8 x 1.0` -> `Valor base x 1.8`
  - v1: `Valor do frete = Valor base x 1.6 x 1.0` -> `Valor base x 1.6`
- Sem valor base da tabela mensal e data do chamado, nao da para informar preco final em R$.
- Fontes: `PROC-042-v2-frete-especial-revisado.md` (secoes 2, 2.1 e 5) e `PROC-042-frete-especial-v1.md` (secoes 2 e 2.1).

