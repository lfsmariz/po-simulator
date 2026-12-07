SPEC-039: Automação de limpeza de sessões em ciclos de limpeza programada

REQ-039-01: A cada ciclo de limpeza programado, o sistema deve identificar e remover sessões inativas e com baixa atividade.
REQ-039-02: A limpeza deve ocorrer em intervalos configuráveis, com opção de definição de horários específicos.
REQ-039-03: Sessões em processo de expiração devem ser priorizadas para limpeza, evitando interrupções de usuários ativos.
REQ-039-04: O sistema deve gerar relatório de limpeza com dados de sessões removidas e motivo da remoção.
REQ-039-05: A automação deve ser compatível com políticas de segurança e conformidade existentes, como expiração diferencial e revogação granular.

ESCOPO: Automação de limpeza de sessões em ciclos programados, com priorização de sessões inativas e compatibilidade com políticas existentes.
CRITERIOS: Dado: Ciclo de limpeza programado; Quando: Sessões inativas ou com baixa atividade; Então: Sessões são removidas e relatório gerado.