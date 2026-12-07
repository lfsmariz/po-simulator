# SPEC-054: Suporte a federação de sessões via API de introspecção em tempo real com validação mútua

## REQ-054-01: Endpoint de introspecção
- Adicionar endpoint `/api/session/introspect` que aceita um token e retorna informações de sessão em formato JSON.

## REQ-054-02: Validação mútua
- A API deve retornar status `200 OK` apenas se o token for válido e a sessão estiver ativa.
- Caso contrário, retornar `401 Unauthorized` ou `403 Forbidden` conforme a violação.

## REQ-054-03: Informações de sessão
- A resposta deve incluir: `valid`, `session_id`, `user_id`, `expires_at`, `permissions`, `origin` e `status`.

## REQ-054-04: Segurança
- O endpoint deve ser protegido com autenticação OAuth2.0 ou API key para evitar abuso.

## Escopo
- Funcionalidade limitada a validação de sessão e não à criação ou modificação de sessões.

## Critérios observáveis
- Dado: Token válido
- Quando: Requisição ao endpoint `/api/session/introspect`
- Então: Resposta com `valid: true` e `session_id` existente

- Dado: Token inválido
- Quando: Requisição ao endpoint `/api/session/introspect`
- Então: Resposta com `valid: false` e `error` descritivo