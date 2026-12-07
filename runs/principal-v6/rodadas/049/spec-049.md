SPEC-049: Expiração baseada em padrões de inatividade para otimizar recursos e segurança

REQ-049-01: Sessão deve expirar automaticamente após um período de inatividade definido.
REQ-049-02: Sessão deve registrar eventos de atividade para calcular o tempo de inatividade.
REQ-049-03: Sessão deve notificar o usuário em tempo real quando estiver próximo do limite de inatividade.
REQ-049-04: Sessão deve permitir configuração de intervalos de inatividade por perfil ou tenant.
REQ-049-05: Sessão deve limpar automaticamente as sessões expiradas após o período de inatividade.

escopo: expiração baseada em inatividade. critérios observáveis: Dado: sessão inativa por mais de X minutos. Quando: após X minutos de inatividade. Então: sessão é expirada e removida do sistema.