# SPEC-004: Monitoramento em tempo real de sessões com alertas de inatividade e uso excessivo

## Requisitos

REQ-004-01: O sistema deve coletar métricas de atividade em tempo real para cada sessão.
REQ-004-02: O sistema deve emitir alertas quando uma sessão permanece inativa por mais de 15 minutos.
REQ-004-03: O sistema deve alertar sobre uso excessivo de sessões, definido como mais de 100 requisições por minuto.
REQ-004-04: Alertas devem incluir identificadores únicos das sessões e timestamps.

## Escopo

- Coleta de métricas de sessão.
- Sistema de alertas baseado em thresholds.
- Registro de eventos de alerta.

## Critérios observáveis

Dado: sessão inativa por mais de 15 minutos.
Quando: o sistema coleta métricas de atividade.
Então: alerta é disparado com identificador da sessão.

Dado: mais de 100 requisições por minuto em uma sessão.
Quando: o sistema coleta métricas de atividade.
Então: alerta é disparado com identificador da sessão e timestamp.