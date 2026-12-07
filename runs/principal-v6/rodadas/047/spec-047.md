# SPEC-047: Priorização de réplicas com base em critérios de resiliência e tolerância a falhas

## REQ-047-01: Priorizar réplicas com maior confiabilidade e menor latência em caso de falha

## REQ-047-02: Priorizar réplicas com histórico de tolerância a falhas superior

## REQ-047-03: Priorizar réplicas com carga de trabalho baixa e recursos disponíveis

## REQ-047-04: Priorizar réplicas que mantiveram sessões ativas durante incidentes anteriores

## Escopo
- Avaliação contínua de métricas de resiliência das réplicas
- Decisão automática de failover baseada em critérios estabelecidos
- Não afetar a consistência em tempo real entre réplicas

## Critérios observáveis
- Dado: Falha em múltiplas réplicas
- Quando: Durante detecção de falha em sessão
- Então: A réplica com maior resiliência é escolhida para failover

- Dado: Réplica com histórico de tolerância a falhas superior
- Quando: Durante detecção de falha em sessão
- Então: A réplica é priorizada para failover

- Dado: Réplica com carga de trabalho baixa
- Quando: Durante detecção de falha em sessão
- Então: A réplica é priorizada para failover

- Dado: Réplica com histórico de manutenção de sessões ativas
- Quando: Durante detecção de falha em sessão
- Então: A réplica é priorizada para failover