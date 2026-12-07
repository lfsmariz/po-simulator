## SPEC-052: Detecção de ataques de força bruta em sessões com bloqueio automático de IPs e notificação em tempo real

### REQ-052-01: Contar tentativas de login falhadas por IP em intervalos de tempo definidos

### REQ-052-02: Bloquear IP temporariamente após exceder limiar de tentativas falhas

### REQ-052-03: Enviar notificação em tempo real ao operador sobre ataques de força bruta detectados

### REQ-052-04: Permitir configuração dinâmica de limiar e intervalo de detecção

### Escopo: A funcionalidade deve ser aplicável a todas as sessões autenticadas, com suporte a múltiplas réplicas e integração com sistemas de notificação existentes.

### Critérios observáveis:
- Dado: IP com 5 tentativas falhas em 5 minutos
- Quando: Após a 5ª tentativa falha
- Então: IP é bloqueado por 15 minutos e notificação é enviada ao operador
- Dado: Configuração de limiar para 3 tentativas em 10 minutos
- Quando: Após a 3ª tentativa falha
- Então: IP é bloqueado por 10 minutos e notificação é enviada ao operador