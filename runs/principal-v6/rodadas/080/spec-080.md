# SPEC-080: Relatório de uso de sessões por região e dispositivo

## RESUMO
Fornecer relatórios detalhados de uso de sessões agrupados por região e dispositivo para análise de SLA e governança.

## ESPECIFICAÇÕES

### REQ-080-01: Dado
O sistema deve coletar dados de uso de sessões, incluindo região e dispositivo, em tempo real.

### REQ-080-02: Quando
Os relatórios devem ser gerados automaticamente a cada hora, com opção de geração sob demanda.

### REQ-080-03: Então
O sistema deve exibir métricas de uso por região e dispositivo, incluindo número de sessões, tempo médio de inatividade e taxa de falhas.

### REQ-080-04: Escopo
A funcionalidade abrange relatórios de uso de sessões, excluindo dados de usuários não autenticados e sessões temporárias.

### REQ-080-05: Critérios Observáveis
- Dado: Coleta de dados de sessões com identificação de região e dispositivo.
- Quando: Relatórios gerados a cada hora e sob demanda.
- Então: Exibição de métricas por região e dispositivo com precisão de 95%.

## ESCOPO
A funcionalidade está limitada à coleta, análise e exibição de dados de sessões por região e dispositivo, sem envolvimento com autenticação ou gestão de permissões.