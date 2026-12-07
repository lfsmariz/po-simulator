# SPEC-086: Priorização de recuperação de sessões críticas em falhas de réplicas

## REQ-086-01: Identificar sessões críticas com base em política definida

## REQ-086-02: Priorizar recuperação de sessões críticas em falhas de réplicas

## REQ-086-03: Notificar operador sobre recuperação de sessões críticas

## Escopo
- Sessões marcadas como críticas por política.
- Recuperação automatizada em falhas de réplicas.
- Notificação de operador para monitoramento.

## Critérios observáveis
- Dado: Falha em réplica.
- Quando: Sessão crítica está afetada.
- Então: Recuperação é priorizada e notificação é enviada ao operador.