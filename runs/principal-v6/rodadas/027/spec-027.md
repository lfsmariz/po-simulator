# SPEC-027: Deteção de falhas em sessões com priorização de recuperação em réplicas de baixa latência

## REQ-027-01: Sistema deve detectar falhas em réplicas de sessão em tempo real.

## REQ-027-02: Sistema deve priorizar recuperação em réplicas com baixa latência e alta confiabilidade.

## REQ-027-03: Sistema deve notificar operador em caso de falha crônica em réplicas.

## REQ-027-04: Sistema deve manter sessões ativas em réplicas funcionais durante recuperação.

## Escopo
- Deteção de falhas em réplicas.
- Priorização de recuperação com métricas de latência e confiabilidade.
- Notificação de falhas crônicas.

## Critérios observáveis
- Dado: Falha em réplica.
- Quando: Após 30 segundos de inatividade.
- Então: Sessão é transferida para réplica com menor latência e notificação ao operador.
- Dado: Falha crônica em réplica.
- Quando: Após 5 minutos de inatividade.
- Então: Notificação de falha crônica e desativação da réplica até reparo.