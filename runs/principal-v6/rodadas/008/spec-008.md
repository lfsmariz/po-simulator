# SPEC-008: Consistência em tempo real entre réplicas com sincronização de sessão distribuída

## REQ-008-01: Sincronização de sessão em tempo real entre réplicas
- Quando uma sessão é criada, modificada ou invalidada, todas as réplicas devem ser atualizadas imediatamente.

## REQ-008-02: Priorização de consistência sobre disponibilidade
- Em caso de falha em uma réplica, o sistema deve priorizar a manutenção da consistência das sessões.

## REQ-008-03: Notificação de atualização de sessão
- Todas as réplicas devem receber notificação de atualizações e aplicá-las antes de processar novas requisições.

## Escopo
- A sincronização deve abranger todas as operações de sessão: criação, atualização, invalidação e histórico.

## Critérios observáveis
- Dado: uma sessão é criada em uma réplica.
- Quando: a réplica primária processa a operação.
- Então: todas as réplicas recebem notificação e atualizam seus dados em tempo real.