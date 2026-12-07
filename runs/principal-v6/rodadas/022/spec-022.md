# SPEC-022: Limitação de dispositivos por usuário

## REQ-022-01: Limite máximo de 3 dispositivos por usuário

## REQ-022-02: Notificação ao usuário quando o limite é atingido

## REQ-022-03: Bloqueio automático de novas sessões além do limite

## REQ-022-04: Exibição de lista de dispositivos ativos no painel de controle do usuário

## Escopo
A funcionalidade deve ser aplicada a todas as sessões autenticadas, com exceção de dispositivos oficiais ou administrativos.

## Critérios observáveis
Dado: usuário tenta iniciar sessão em novo dispositivo.
Quando: limite de dispositivos atingido.
Então: sessão é bloqueada e notificação é exibida ao usuário.