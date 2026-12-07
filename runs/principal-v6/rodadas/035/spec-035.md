## SPEC-035: Políticas de sessão por tenant com validação em tempo real de regras de acesso

### Objetivo
Permitir que cada tenant defina políticas de sessão específicas, garantindo controle granular e segurança.

### Requisitos
- REQ-035-01: Cada tenant deve possuir um conjunto de regras de acesso personalizadas para sessões.
- REQ-035-02: As regras devem ser validadas em tempo real durante a autenticação e autorização.
- REQ-035-03: A validação deve integrar-se com políticas globais, priorizando regras do tenant.
- REQ-035-04: Alterações nas regras do tenant devem ser aplicadas imediatamente, sem interrupção de sessões ativas.

### Escopo
- Implementação de mecanismo de carregamento e validação de políticas por tenant.
- Integração com sistema de gerenciamento de tenants existente.
- Notificação de mudanças de política para operadores e usuários afetados.

### Critérios Observáveis
- Dado: Um tenant define regras de acesso para sessões.
- Quando: Uma requisição autenticada chega ao sistema.
- Então: A sessão é autorizada ou rejeitada com base nas regras do tenant e nas políticas globais.