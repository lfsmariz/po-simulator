# SPEC-070: Validação Mútua de Sessão via API de Introspecção

## REQ-070-01: Implementar endpoint de introspecção para validação de sessão em federações
- O endpoint deve aceitar um token e retornar informações de validade, contexto e origem.
- A resposta deve incluir status de validade, tempo restante e origem da sessão.

## REQ-070-02: Integração com provedores federados para validação mútua
- Sistemas federados devem usar o endpoint para validar tokens antes de autorizar acesso.
- A validação deve incluir checagem de origem e contexto da sessão.

## REQ-070-03: Notificação em tempo real de sessões inválidas em federações
- Caso uma sessão seja invalidada, o sistema deve notificar todos os provedores federados.
- A notificação deve incluir o token e o motivo da invalidação.

## Escopo
- A funcionalidade é limitada a federações de sessão e não afeta sistemas autônomos.

## Critérios Observáveis
- Dado: Token de sessão enviado para introspecção.
- Quando: A validação é solicitada por um sistema federado.
- Então: A resposta deve indicar a validade, origem e contexto da sessão com precisão.