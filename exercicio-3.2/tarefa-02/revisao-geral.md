# Revisao minuciosa - feedback handler (spec3.2)

Base: `spec3.2.md` (snippet simulado do Copilot) e resumo do `AGENTS.md` informado no enunciado:
- TypeScript strict mode
- Zod para validacao de input
- pino para logging (nunca `console.log`)
- nunca logar dados pessoais
- imports estaticos no topo (nunca `require` dinamico)

## Escopo e metodo

- Escopo analisado: funcao `feedbackHandler` e registro `app.http('feedback', ...)` do snippet em `spec3.2.md`.
- Criterio de classificacao (um tipo principal por item):
  1. **violacao do AGENTS.md**
  2. **problema de seguranca**
  3. **bug potencial**

## Achados (com profundidade)

### 1) Cast inseguro com `as any`
- **Evidencia:** `const body = await request.json() as any;`
- **Classificacao:** **violacao do AGENTS.md**
- **Impacto tecnico:** o cast elimina verificacao de tipos e mascara payload malformado; erros passam para runtime em pontos distantes.
- **Cenario de falha:** `body.rating` como string, array ou objeto inesperado; o handler segue e persiste dados invalidos.
- **Risco agregado:** reduz rastreabilidade de erro e dificulta auditoria.

### 2) Ausencia de validacao deterministica com Zod
- **Evidencia:** nenhum `z.object(...)`/`safeParse(...)` antes de montar `feedback`.
- **Classificacao:** **violacao do AGENTS.md**
- **Impacto tecnico:** contrato de entrada nao e garantido; campos obrigatorios podem faltar, ter tipo incorreto ou tamanho invalido.
- **Cenario de falha:** `queryId` vazio, `rating` fora de faixa, `attendantEmail` invalido; sistema grava lixo e compromete analytics.
- **Risco agregado:** quebra o principio de harness deterministico do exercicio.

### 3) Logging com `console.log`
- **Evidencia:** `console.log('Feedback recebido:', JSON.stringify(feedback));`
- **Classificacao:** **violacao do AGENTS.md**
- **Impacto tecnico:** logging sem padronizacao estruturada (sem nivel, sem campos consistentes, sem politica de redacao/sanitizacao).
- **Cenario de falha:** dificuldade de observabilidade em producao e inconsistencias em correlacao de eventos.
- **Risco agregado:** telemetria fraca para investigacao de incidentes.

### 4) Exposicao de dado pessoal em log (`attendantEmail`)
- **Evidencia:** `attendantEmail` entra no objeto `feedback` que e serializado no log.
- **Classificacao:** **problema de seguranca**
- **Impacto tecnico:** vazamento de PII em trilhas de log (replicacao em storage, SIEM, backups, exportacoes).
- **Cenario de falha:** acesso amplo a logs por perfis operacionais e terceiros; incidente de privacidade/compliance.
- **Risco agregado:** aumenta superficie de exposicao de dados sensiveis.

### 5) `require` dinamico dentro do handler
- **Evidencia:** `const { CosmosClient } = require('@azure/cosmos');`
- **Classificacao:** **violacao do AGENTS.md**
- **Impacto tecnico:** quebra padrao de import estatico, dificulta analise estatica e pode aumentar risco de comportamento inconsistente em runtime.
- **Cenario de falha:** erro de carga em ambiente empacotado/otimizado; falhas intermitentes de bootstrap.
- **Risco agregado:** menor previsibilidade operacional.

### 6) Sem tratamento de erro no parse do body e na escrita no Cosmos
- **Evidencia:** `await request.json()` e `await container.items.create(feedback)` sem `try/catch`.
- **Classificacao:** **bug potencial**
- **Impacto tecnico:** qualquer excecao derruba fluxo sem resposta controlada; pode retornar erro generico e sem contexto para cliente.
- **Cenario de falha:** JSON invalido, timeout no Cosmos, erro de autenticacao/limite de throughput.
- **Risco agregado:** indisponibilidade parcial e UX ruim.

### 7) Resposta fixa `200 OK` para qualquer execucao bem sucedida parcial
- **Evidencia:** `return { status: 200, body: 'OK' };`
- **Classificacao:** **bug potencial**
- **Impacto tecnico:** contrato HTTP pobre; nao diferencia validacao, erro de dependencia, ou sucesso real com metadados.
- **Cenario de falha:** cliente interpreta sucesso onde deveria haver `400/422/500` com payload de erro.
- **Risco agregado:** dificulta retentativa correta e monitoramento por status code.

### 8) Variavel de ambiente critica sem validacao previa
- **Evidencia:** `new CosmosClient(process.env.COSMOS_CONNECTION_STRING);`
- **Classificacao:** **bug potencial**
- **Impacto tecnico:** se a env var estiver ausente/malformada, falha ocorre tardiamente em runtime.
- **Cenario de falha:** deploy com configuracao incompleta em ambiente novo; endpoint fica indisponivel.
- **Risco agregado:** incidente evitavel por fail-fast na inicializacao.

### 9) Endpoint sem guarda de metodo/contrato no proprio handler
- **Evidencia:** registro `app.http('feedback', { methods: ['POST'], handler: feedbackHandler })` sem validacoes explicitas adicionais no handler.
- **Classificacao:** **bug potencial**
- **Impacto tecnico:** dependencia total da camada de roteamento; handler nao se protege contra invocacoes indevidas ou payloads inesperados.
- **Cenario de falha:** chamada interna/teste com objeto fora do contrato; comportamento indefinido.
- **Risco agregado:** reduz robustez defensiva do modulo.

## Resumo executivo

- Total de achados: **9**
- Violacoes do AGENTS.md: **4**
- Problemas de seguranca: **1**
- Bugs potenciais: **4**

Prioridade sugerida de correcao:
1. remover log de PII e trocar `console.log` por logger padrao;
2. introduzir validacao Zod + eliminar `as any`;
3. adicionar tratamento de erro e respostas HTTP adequadas;
4. substituir `require` dinamico por import estatico e validar env var em fail-fast.
