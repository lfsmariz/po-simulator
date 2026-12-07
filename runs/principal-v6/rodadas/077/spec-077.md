# SPEC-077: Failover seletivo por carga e segurança

## REQ-077-01: Failover automático com priorização de sessões com carga baixa e alta segurança

### Escopo
- Implementar mecanismo de failover que priorize sessões com menor carga e maior segurança.
- Garantir que apenas sessões afetadas por falhas sejam movidas para réplicas saudáveis.

### Critérios observáveis
- Dado: Falha em réplica principal.
- Quando: Sessões ativas são monitoradas.
- Então: Sessões com carga baixa e alta segurança são priorizadas para failover.

## REQ-077-02: Exclusão de sessões com risco elevado durante failover
- Sessões com atividade suspeita ou risco de segurança são descartadas no processo de failover.
- Dado: Falha em réplica.
- Quando: Sessões são analisadas.
- Então: Sessões com risco são excluídas do failover.

## REQ-077-03: Registro de failover seletivo em logs
- Registros devem incluir sessões movidas, motivos e estado final.
- Dado: Falha e failover.
- Quando: Processo é concluído.
- Então: Logs são atualizados com detalhes do failover seletivo.