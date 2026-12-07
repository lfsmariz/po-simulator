SPEC-089: Revogação automática de sessões com base em risco de exposição de dados sensíveis
REQ-089-01: Sessões que envolvam dados sensíveis devem ser revogadas automaticamente quando um risco de exposição for identificado.
REQ-089-02: A revogação deve ocorrer imediatamente após a detecção do risco, sem necessidade de intervenção manual.
REQ-089-03: A revogação deve ser notificada ao operador responsável pela sessão afetada.
REQ-089-04: O sistema deve priorizar a revogação de sessões com dados sensíveis em situações de incidente crítico.

ESCOPO: A funcionalidade abrange apenas sessões que contenham dados sensíveis e que sejam identificadas como risco durante a análise de risco de dados.
CRITERIOS: Dado um risco de exposição de dados sensíveis em uma sessão, o sistema deve revogar a sessão automaticamente e notificar o operador. Quando uma sessão for revogada por essa razão, o operador deve receber notificação em tempo real. A revogação deve ocorrer antes da exposição dos dados sensíveis em caso de incidente crítico.