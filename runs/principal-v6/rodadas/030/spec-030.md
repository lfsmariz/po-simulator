# SPEC-030: Revogação granular por dispositivo com bloqueio automático de sessões suspeitas

## Requisitos

REQ-030-01: Cada sessão deve estar associada a um ou mais dispositivos.
REQ-030-02: O sistema deve permitir revogação de sessão por dispositivo, independentemente do usuário.
REQ-030-03: Quando um dispositivo é marcado como suspeito, todas as sessões associadas a ele devem ser revogadas automaticamente.
REQ-030-04: O sistema deve notificar o usuário sobre a revogação de sessão por dispositivo e sugerir ações de segurança.
REQ-030-05: A revogação por dispositivo não afeta sessões associadas a outros dispositivos válidos.

## Escopo

A funcionalidade abrange a associação de dispositivos a sessões, a detecção de dispositivos suspeitos e a revogação automática de sessões vinculadas a esses dispositivos.

## Critérios observáveis

Dado: dispositivo marcado como suspeito;
Quando: ocorrer a detecção automática de atividade anormal;
Então: todas as sessões associadas ao dispositivo devem ser revogadas e notificadas ao usuário em tempo real.