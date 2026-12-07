# SPEC-046: Gestão de operadores por grupo com atribuição de permissões e notificação de ações

## REQ-046-01: Operador deve pertencer a um grupo com permissões definidas
## REQ-046-02: Grupo deve ter permissões de leitura, escrita ou administração sobre sessões
## REQ-046-03: Operador deve receber notificação em tempo real de ações em sessões sob sua responsabilidade
## REQ-046-04: Notificação deve incluir ação, sessão afetada e timestamp
## REQ-046-05: Permissões do grupo devem ser configuráveis por administrador
## Escopo: Atribuição de permissões por grupo, notificação de ações, e controle de sessões por operador
## Critérios observáveis:
- Dado: Operador pertence a um grupo com permissões definidas
- Quando: Ação ocorre em sessão sob responsabilidade do grupo
- Então: Notificação é enviada ao operador com detalhes da ação
- Dado: Administrador configura permissões por grupo
- Quando: Operador tenta executar ação
- Então: Ação é permitida ou negada conforme permissões do grupo