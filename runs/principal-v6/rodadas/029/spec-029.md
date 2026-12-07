# SPEC-029: Expiração diferencial por atividade

## Objetivo
Explicar a expiração de sessões com base no último acesso ou atividade, priorizando recursos e segurança.

## Requisitos
- REQ-029-01: Sessão expira após um período sem atividade, definido por política de expiração.
- REQ-029-02: Sessão mantém-se ativa enquanto há interação ou evento associado.
- REQ-029-03: Sistema deve monitorar atividade em tempo real e atualizar status da sessão.
- REQ-029-04: Expiração deve ser aplicada a todas as réplicas e instâncias simultaneamente.

## Escopo
Política de expiração diferencial aplicada a todas as sessões ativas, com base em último acesso ou evento.

## Critérios observáveis
- Dado: Sessão criada há mais de 15 minutos sem atividade.
- Quando: Sistema monitora inatividade por mais de 15 minutos.
- Então: Sessão é marcada como expirada e removida após validação.

- Dado: Sessão com atividade recente.
- Quando: Sistema detecta interação ou evento.
- Então: Sessão mantém-se ativa e não expira.