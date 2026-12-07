# SPEC-020: Relatório de uso de sessões por usuário e grupo

## Objetivo
Gerar relatórios de uso de sessões por usuário e grupo para auxiliar na gestão de SLA e governança.

## Requisitos

REQ-020-01: O sistema deve permitir a geração de relatórios de uso de sessões por usuário e grupo.
REQ-020-02: Os relatórios devem incluir métricas como tempo de sessão, atividade, e número de acessos.
REQ-020-03: O sistema deve suportar filtros por período, usuário, grupo e tipo de sessão.
REQ-020-04: Os relatórios devem ser exportáveis em formato CSV e PDF.
REQ-020-05: O sistema deve notificar usuários com permissões de gestão sobre a disponibilidade de novos relatórios.

## Escopo
- Coleta de dados de sessões para relatórios.
- Geração de relatórios com métricas relevantes.
- Exportação e notificação de relatórios.

## Critérios Observáveis
- Dado: Relatório de uso de sessões gerado.
- Quando: Solicitação de relatório feita.
- Então: Relatório exportado em CSV e PDF com métricas corretas e notificação enviada.