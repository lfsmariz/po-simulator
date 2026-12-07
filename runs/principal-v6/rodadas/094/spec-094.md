# SPEC-094: Validação mútua de sessões federadas via API de introspecção

## Objetivo
Garantir validação mútua de sessões federadas entre tenants via API de introspecção.

## Requisitos
### REQ-094-01: A API de introspecção deve suportar validação mútua de sessões federadas entre tenants.
### REQ-094-02: A validação mútua deve incluir verificação de assinatura e origem da sessão.
### REQ-094-03: A validação mútua deve ser realizada em tempo real para evitar sessões não autorizadas.
### REQ-094-04: A API de introspecção deve retornar informações sobre a sessão, incluindo tenant, origem e status.

## Escopo
Implementação de uma API de introspecção que suporte validação mútua de sessões federadas entre tenants.

## Critérios de aceitação
Dado: Uma sessão federada entre tenants.
Quando: A API de introspecção é solicitada para validar a sessão.
Então: A sessão é validada com verificação de assinatura e origem, retornando informações sobre a sessão e status de validade.