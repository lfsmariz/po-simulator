SPEC-098: Priorização de limpeza de sessões inativas por região para otimizar recursos e segurança

REQ-098-01: O sistema deve identificar sessões inativas por região e priorizar sua limpeza com base em critérios geográficos e de risco.
REQ-098-02: A limpeza deve ser executada em ciclos programados, com prioridade para regiões com maior risco de exposição de dados.
REQ-098-03: O sistema deve registrar e relatar a quantidade de sessões limpas por região em relatórios de SLA e governança.

escopo: A funcionalidade abrange a identificação, priorização e limpeza de sessões inativas em ambientes multi-regional.
critérios observáveis:
Dado: Sessão inativa em região com risco alto.
Quando: Ciclo de limpeza programado.
Então: Sessão é removida e registrada em relatório regional.