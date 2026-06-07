# Respostas v2 - Extracao da conversa

## Interacao 1
**Usuario:** Qual o prazo de devolucao para carga perigosa?

**Assistente:**
Resposta objetiva:
- Para carga perigosa, nao ha prazo de devolucao no processo padrao.
- Cargas perigosas (classes 1 a 6) nao sao elegiveis para devolucao padrao.
- O encaminhamento correto e tratamento individual com Gestao de Riscos (ramal 4500).
- O prazo geral de 7 dias uteis existe, mas nao se aplica a essa excecao.

Base documental:
- [Fonte: `POL-001-politica-devolucao.md`, versao 3.1, secao 3.2]
- [Fonte: `POL-001-politica-devolucao.md`, versao 3.1, secao 3.1]

## Interacao 2
**Usuario:** Meu cliente e Gold, qual o SLA de resolucao?

**Assistente:**
Resposta objetiva:
- Para cliente Gold, o SLA de resolucao de chamados gerais e de ate 24h uteis.
- Se for incidente critico, o SLA de resolucao e de ate 4h.

Base documental:
- [Fonte: `SLA-2024-tabela-sla-clientes.md`, versao 2024.1, secao 2]

## Interacao 3
**Usuario:** Quanto custa o frete para 600kg para Manaus?

**Assistente:**
Resposta objetiva:
- Para 600kg, o fator de peso e 1.0.
- Para Manaus (regiao Norte), o multiplicador e 1.8 na v2 e 1.6 na v1 (somente em transicao para chamados anteriores a 01/12/2023).
- Formula:
  - v2: `Valor do frete = Valor base x 1.8 x 1.0` -> `Valor base x 1.8`
  - v1: `Valor do frete = Valor base x 1.6 x 1.0` -> `Valor base x 1.6`
- Nao e possivel informar o valor final sem valor base da tabela mensal e data do chamado.

Base documental:
- [Fonte: `PROC-042-v2-frete-especial-revisado.md`, versao 2.0, secao 2.1]
- [Fonte: `PROC-042-v2-frete-especial-revisado.md`, versao 2.0, secao 5]
- [Fonte: `PROC-042-frete-especial-v1.md`, versao 1.0, secao 2.1]

## Interacao 4
**Usuario:** criar um novo arquivo com o nome system-prompt-novatech-v2.md...

**Assistente:**
Resposta objetiva:
- Foi criado o arquivo `exercicio-1.2/system-prompt-novatech-v2.md` com base no `system-prompt-novatech.md` e melhorias solicitadas.
- Foram incluidos constraints mais especificos, mapeamento estatico/dinamico de contexto e secao de analise critica de falhas.
- Foram adicionados novos exemplos para conflito de versoes, lacuna de cobertura e devolucao de carga perigosa.

Base documental:
- [Fonte: `exercicio-1.2/system-prompt-novatech-v2.md`]
- [Fonte: `exercicio-1.2/system-prompt-novatech.md`]
- [Fonte: `exercicio-1.2/contexto-prompt-novatech.md`]

