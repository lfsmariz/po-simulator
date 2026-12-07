## SPEC-085: Notificação de expiração prévia de sessão com sugestão de renovação automática

### Requisitos
- REQ-085-01: A sessão deve notificar o usuário com antecedência da expiração iminente.
- REQ-085-02: A notificação deve ser contextualizada com base na atividade do usuário.
- REQ-085-03: A notificação deve incluir uma sugestão de renovação automática da sessão.
- REQ-085-04: A renovação automática deve ser opcional e configurável pelo usuário.
- REQ-085-05: A notificação não deve interromper a experiência do usuário, mas deve ser visível e não invasiva.

### Escopo
- A notificação será enviada durante a sessão ativa, antes da expiração.
- A notificação deve ser exibida em múltiplos canais (interface web, app móvel, etc.).
- A renovação automática deve ser compatível com as políticas de segurança vigentes.

### Critérios Observáveis
- Dado: Sessão com tempo de expiração iminente.
- Quando: A sessão está em atividade e o tempo restante é menor que o limite configurado.
- Então: O usuário recebe uma notificação com sugestão de renovação automática, sem interrupção da experiência.