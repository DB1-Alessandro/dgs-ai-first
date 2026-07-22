# Skill: domain/react-panel-components

## Contexto
- Use esta skill para manter padrao de componentes React do painel interno.
- Ela melhora reuso e previsibilidade da UI.

## Entrada
- Caso de uso de UI (card, formulario, lista).
- Contrato de props e eventos.
- Dependencia: `foundation/typescript-conventions`.

## Saida
- Componente em `src/web/src/components/` com props tipadas.
- Estados explicitos de loading, erro e vazio.
- Teste de comportamento basico do componente.

## Checklist
- [ ] Props sem `any`.
- [ ] Estado de erro tratado.
- [ ] Estado vazio tratado.
- [ ] Teste de render/comportamento incluido.

