# SPEC-087: Priorização de sessões com base em risco de segurança em falhas parciais

## REQ-087-01: Identificação de sessões críticas com risco elevado de impacto em segurança

## REQ-087-02: Priorização automática de sessões críticas durante failover parcial

## REQ-087-03: Registro de métricas de risco por sessão para análise de segurança

## Escopo
Priorização de sessões com base em critérios de risco de segurança durante falhas parciais.

## Critérios observáveis
Dado: Falha parcial em réplica;
Quando: Sessões críticas identificadas;
Então: Sessões críticas são priorizadas na recuperação e failover automático.