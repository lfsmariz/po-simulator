# SPEC-023: Rastreamento de sessão por dispositivo

## RESUMO
Nova capacidade: identificação de dispositivos associados a uma sessão para auditoria e rastreabilidade.

## SPEC-023
### REQUISITO
REQ-023-01: Cada sessão deve associar um ou mais dispositivos identificados por ID único.
REQ-023-02: A associação de dispositivos deve ser registrada em tempo real e persistida.
REQ-023-03: A sessão deve permitir a verificação de dispositivos associados em tempo real.
REQ-023-04: Dispositivos associados a uma sessão devem ser listados em relatórios de auditoria.

### ESCOPO
- Registro de dispositivos em sessão.
- Consulta de dispositivos associados a sessão.
- Exclusão de dispositivos associados a sessão.

### CRITÉRIOS
Dado: sessão criada com dispositivo A.
Quando: outro dispositivo B tenta acessar a sessão.
Então: dispositivo B é registrado como associado à sessão.

Dado: relatório de auditoria solicitado.
Quando: sistema gera relatório de sessões.
Então: dispositivos associados a cada sessão são listados no relatório.