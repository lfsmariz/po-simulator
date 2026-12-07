SPEC-069: Detecção de padrões de uso anômalo por usuário com ação automática de bloqueio e notificação
REQ-069-01: O sistema deve monitorar padrões de uso por usuário em tempo real, incluindo frequência, horários e tipos de ações.
REQ-069-02: Quando um padrão for identificado como anômalo (por algoritmo de detecção de anomalias), o sistema deve bloquear automaticamente a sessão associada.
REQ-069-03: O sistema deve notificar os operadores e o usuário afetado sobre a ação de bloqueio, incluindo motivo e sugestão de ação.
REQ-069-04: A detecção deve ser baseada em métricas históricas e comportamentos comuns para minimizar falsos positivos.
REQ-069-05: A detecção e ação devem ocorrer em tempo real, sem impacto significativo na performance do sistema.

escopo: Detecção de padrões de uso anômalo, bloqueio automático e notificação.
critérios observáveis: Dado um padrão de uso anômalo, o sistema deve bloquear a sessão em até 500 ms e notificar em 1 segundo.

alterações: adicionar - detecção de uso anômalo por usuário, ação automática de bloqueio e notificação.