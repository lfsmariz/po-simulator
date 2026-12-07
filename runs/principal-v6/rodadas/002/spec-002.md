# SPEC-002: Limite de sessões por usuário

## REQ-002-01: Cada usuário só pode ter uma sessão ativa simultaneamente.

## REQ-002-02: Quando um novo login ocorre, a sessão antiga do mesmo usuário é automaticamente invalidada.

## REQ-002-03: A validação deve ocorrer antes da autorização de acesso a rotas protegidas.

## Escopo
A regra se aplica a todas as instâncias do sistema, incluindo réplicas.

## Critérios observáveis
Dado: usuário tenta acessar rota protegida com nova sessão.
Quando: sistema verifica sessões ativas do mesmo usuário.
Então: a sessão antiga é invalidada e a nova é autorizada, se houver uma única sessão ativa.

## Revisão pendente
Não há alterações a serem revogadas ou substituídas nesta rodada.