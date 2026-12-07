# SPEC-061: Detecção de sessões compartilhadas com bloqueio automático de múltiplas conexões por usuário

## Requisitos

REQ-061-01: Sessão deve identificar o dispositivo e o IP de origem de conexão.
REQ-061-02: Sistema deve monitorar conexões por usuário em tempo real.
REQ-061-03: Se detectar mais de uma conexão ativa por usuário, bloquear automaticamente a sessão mais antiga.
REQ-061-04: Notificação em tempo real ao usuário bloqueado com sugestão de autenticação adicional.
REQ-061-05: Registros de bloqueio devem incluir detalhes da sessão bloqueada e motivo.

## Escopo

- Detecção de múltiplas sessões por usuário.
- Bloqueio automático da sessão mais antiga.
- Notificação ao usuário bloqueado.
- Registros de eventos de bloqueio.

## Critérios Observáveis

Dado: Conexão de usuário de origem IP e dispositivo.
Quando: Mais de uma sessão ativa por usuário.
Então: A sessão mais antiga é bloqueada e o usuário recebe notificação.

Dado: Tentativa de acesso a sessão bloqueada.
Quando: Acesso feito por usuário com sessão antiga bloqueada.
Então: Acesso negado com notificação de sessão bloqueada.