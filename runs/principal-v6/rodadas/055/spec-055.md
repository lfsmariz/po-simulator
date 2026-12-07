# SPEC-055: Políticas de sessão por tenant com limitação de tempo por região e atividade

## REQ-055-01: Cada tenant deve ter políticas configuráveis que limitam sessões por região e padrões de atividade.

## REQ-055-02: Sessões vinculadas a regiões específicas devem expirar após tempo definido conforme políticas do tenant.

## REQ-055-03: Sessões com atividade inativa por período definido devem ser automaticamente revogadas conforme políticas do tenant.

## REQ-055-04: O sistema deve notificar operadores em tempo real sobre violações das políticas de sessão por tenant.

## Escopo
- Aplica-se a todos os tenants configurados com políticas de região e atividade.
- Não afeta sessões não vinculadas a nenhum tenant.

## Critérios observáveis
- Dado: tenant configurado com política de região e atividade.
- Quando: sessão for criada ou mantida em região ou atividade fora das políticas.
- Então: sessão deve expirar ou ser revogada automaticamente, com notificação ao operador.