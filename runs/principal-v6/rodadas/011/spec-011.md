## SPEC-011: Análise de risco de dados em sessão com alertas de violação de privacidade

### Requisitos

REQ-011-01: A sessão deve analisar os dados armazenados em tempo real para identificar dados sensíveis.
REQ-011-02: O sistema deve emitir alertas em tempo real quando dados sensíveis são armazenados ou acessados em sessão.
REQ-011-03: Alertas devem incluir tipo de dado, contexto de acesso e sugestão de ação.
REQ-011-04: A análise deve ser feita sem impactar a performance da sessão.

### Escopo
Análise de risco de dados em sessão, com alertas de violação de privacidade e retenção inadequada.

### Critérios observáveis
Dado: Dados sensíveis são detectados durante a sessão.
Quando: Dados são armazenados ou acessados em sessão.
Então: Alerta é emitido com informações sobre o risco e sugestão de ação.