# SPEC-009: Limitação de tempo de sessão por atividade

## Requisitos

REQ-009-01: A sessão deve expirar após um período de inatividade definido pelo administrador.

REQ-009-02: A inatividade é definida como ausência de requisições autenticadas durante o período configurado.

REQ-009-03: A expiração deve ser automatica e não requer intervenção do usuário.

REQ-009-04: A configuração do tempo de inatividade deve ser ajustável via interface de administração.

## Escopo

- Implementação do mecanismo de expiração baseado em inatividade.
- Atualização da lógica de manutenção de sessão para incluir contagem de inatividade.
- Adição de um novo campo na estrutura de sessão para armazenar o timestamp da última atividade.

## Critérios Observáveis

Dado: sessão criada há 1 hora e sem atividade.
Quando: passado o tempo configurado para inatividade.
Então: sessão é automaticamente invalidada e removida do sistema.