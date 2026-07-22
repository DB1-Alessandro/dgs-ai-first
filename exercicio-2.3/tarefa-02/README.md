# Tarefa 02 - Matriz de ownership e consumo de skills

Base: `spec2.md`, `spec.md`, `cenario-2-continuacao.md` e skills definidas em `exercicio-2.3/tarefa-01/skills/`.

Esta tarefa documenta, para cada skill, os metadados operacionais pedidos:
- nome,
- frase-ativacao (descricao reconhecivel por agente),
- quem cria (papel),
- quem consome (papel + agentes),
- frequencia de uso estimada,
- criticidade opcional para priorizacao em pipeline.

## Escala de frequencia usada
- **Alta:** usada em quase toda implementacao do dia a dia.
- **Media:** usada recorrentemente por modulo/feature.
- **Baixa:** usada em momentos pontuais (onboarding, decisoes, artefatos ocasionais).

## Escala de criticidade usada
- **Obrigatoria:** skill base para qualidade minima de entrega e gate de pipeline.
- **Recomendada:** forte impacto de consistencia, mas nao bloqueia todo fluxo.
- **Opcional:** uso pontual por contexto especifico.

## Arquivos desta entrega
- `skills-matriz.md`: matriz consolidada de todas as skills.
- `skills-matriz-por-nivel.md`: mesma visao separada por Foundation, Domain e Artifact.

