### SPEC-036: Versionamento de sessão com compatibilidade entre versões de clientes e servidores

**REQ-036-01**: Cada sessão deve incluir um campo `versão` que identifica a versão do sistema que a criou.
**REQ-036-02**: O sistema deve suportar a leitura de sessões criadas em versões anteriores, mantendo a funcionalidade básica.
**REQ-036-03**: O sistema deve notificar o cliente caso uma sessão contenha uma versão incompatível com a que está sendo executada.
**REQ-036-04**: A compatibilidade deve ser garantida para as funcionalidades essenciais, enquanto funcionalidades novas em versões posteriores devem ser ignoradas em sessões anteriores.

**Escopo**: Apenas sessões criadas em versões anteriores devem ser compatíveis com versões posteriores. A compatibilidade não é retroativa para versões anteriores.

**Critérios observáveis**: Dado uma sessão criada em versão X, quando acessada por um sistema em versão Y > X, o sistema deve reconhecer a sessão e permitir acesso básico, mas notificar sobre a incompatibilidade de funcionalidades adicionais. Quando acessada por um sistema em versão Y < X, o sistema deve rejeitar ou limitar a sessão com base na versão mínima suportada.