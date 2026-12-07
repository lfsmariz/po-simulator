## SPEC-071: Validação de origem de Webhooks

### Requisitos

REQ-071-01: Webhooks recebidos devem ser validados com assinatura criptográfica emitida pela fonte confiável.
REQ-071-02: Sistemas devem rejeitar Webhooks que não possuam assinatura válida ou que não correspondam ao padrão esperado.
REQ-071-03: A validação deve ser realizada antes da processamento dos dados da notificação.
REQ-071-04: Caso a assinatura seja inválida ou ausente, o sistema deve registrar o evento como suspeito e notificar operador.

### Escopo

- Implementar mecanismo de validação de assinatura para Webhooks.
- Registrar e notificar eventos de Webhooks inválidos.
- Manter compatibilidade com protocolos de assinatura existentes.

### Critérios Observáveis

Dado: Webhook recebido com assinatura.
Quando: A assinatura não corresponde à chave pública registrada.
Então: O evento é marcado como suspeito e registrado no log de segurança.

Dado: Webhook recebido com assinatura válida.
Quando: Processamento do evento é iniciado.
Então: A notificação é tratada como confiável e os dados são processados conforme especificado.