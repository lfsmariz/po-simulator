SPEC-018: Failover automático com priorização de réplicas com carga baixa e alta confiabilidade

REQ-018-01: O sistema deve identificar automaticamente réplicas com carga de CPU e memória abaixo do limiar definido.
REQ-018-02: O sistema deve migrar sessões para réplicas com menor carga e maior confiabilidade em caso de falha.
REQ-018-03: O sistema deve garantir que a migração de sessão seja transparente para o usuário e não interrompa a experiência.
REQ-018-04: O sistema deve priorizar réplicas com maior confiabilidade, conforme métricas de disponibilidade e tempo de resposta.

Escopo: Implementação de lógica de failover com análise de carga e confiabilidade em réplicas.
Critérios observáveis: Dado: Falha em instância. Quando: Detecção de falha. Então: Sessões são migradas para réplicas com carga e confiabilidade adequadas sem interrupção do usuário.