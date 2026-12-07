SPEC-081: Proteção contra ataques de sessão compartilhada com detecção de múltiplas conexões por dispositivo

REQ-081-01: Sessão deve ser vinculada ao dispositivo de origem da conexão.
REQ-081-02: Sistema deve monitorar conexões simultâneas por dispositivo e usuário.
REQ-081-03: Quando uma sessão for detectada em uso simultâneo por dispositivos diferentes, ela deve ser bloqueada automaticamente.
REQ-081-04: Notificação deve ser enviada ao usuário sobre o bloqueio da sessão e sugestão de autenticação reforçada.
REQ-081-05: Registro de eventos de sessão compartilhada deve ser armazenado para auditoria e análise de risco.

escopo: Proteção contra reutilização de sessões em múltiplos dispositivos por usuário.
critérios observáveis:
Dado: Sessão criada por usuário em dispositivo A;
Quando: A mesma sessão é utilizada em dispositivo B;
Então: Sessão é bloqueada e notificação é enviada ao usuário.