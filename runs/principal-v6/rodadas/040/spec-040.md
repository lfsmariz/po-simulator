# SPEC-040: Relatório de uso de sessões por tenant

## Requisitos

REQ-040-01: O sistema deve gerar relatórios de uso de sessões por tenant em intervalos definidos.
REQ-040-02: Relatórios devem incluir métricas como número de sessões ativas, tempo médio de sessão e taxa de falhas por tenant.
REQ-040-03: Os relatórios devem ser exportáveis para formatos como CSV e PDF.
REQ-040-04: O sistema deve permitir filtros por período e tipo de sessão.
REQ-040-05: Alertas devem ser gerados quando o uso de sessões por tenant excede um limite pré-definido.

## Escopo

A funcionalidade abrange a coleta, agregação e exibição de dados de uso de sessões por tenant. Não inclui análise de dados de sessão individual.

## Critérios Observáveis

Dado: Tenant X, período Y, tipo de sessão Z.
Quando: O sistema gera relatórios a cada hora.
Então: O relatório inclui métricas de uso de sessões por tenant e alertas quando o uso excede um limite definido.