# SPEC-066: Priorização de sessões em falhas parciais com redistribuição de carga entre réplicas

## REQ-066-01: Priorizar sessões ativas durante falhas parciais
- Durante falhas parciais em réplicas, sessões ativas devem ser priorizadas para redistribuição.

## REQ-066-02: Redistribuição de carga com base em métricas de saúde
- Sessões ativas devem ser redistribuídas para réplicas com maior saúde e menor carga.

## REQ-066-03: Notificação de redistribuição de sessões
- Sessões redistribuídas devem ser notificadas com status atualizado e nova réplica responsável.

## REQ-066-04: Evitar interrupção de sessões durante redistribuição
- A redistribuição deve ser transparente para o usuário e não interromper a sessão ativa.

## Escopo
- Funcionalidade limitada a falhas parciais em réplicas, não falhas totais.

## Critérios Observáveis
- Dado: Falha parcial em uma réplica.
- Quando: Sessões ativas estão em execução.
- Então: Sessões são redistribuídas para réplicas funcionais sem interrupção.