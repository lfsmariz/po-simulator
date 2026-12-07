# SPEC-092: Priorização de sessões por segurança e latência

## REQ-092-01: Priorizar sessões com base em critérios de segurança e latência
- REQ-092-02: Sessões em regiões com alto risco de segurança são priorizadas em falhas parciais
- REQ-092-03: Réplicas com menor latência são priorizadas para sessões críticas
- REQ-092-04: A priorização é aplicada em falhas parciais e durante a sincronização de sessão

## Escopo
- A priorização é aplicada apenas em sessões críticas e em falhas parciais.
- Não afeta sessões normais ou não críticas.

## Critérios observáveis
- Dado: Falha parcial em réplicas.
- Quando: Sessão críticas estão em andamento.
- Então: A sessão é priorizada com base em segurança e latência.

- Dado: Sessão em região de alto risco.
- Quando: Falha parcial ocorre.
- Então: A sessão é priorizada para recuperação e continuidade operacional.