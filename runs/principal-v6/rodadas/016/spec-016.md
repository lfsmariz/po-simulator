# SPEC-016: Versionamento de sessão para compatibilidade retroativa

## Obrigações
REQ-016-01: Cada sessão deve conter um campo `version` com o número da versão do formato de sessão em que foi criada.
REQ-016-02: O sistema deve suportar a leitura e interpretação de sessões criadas em versões anteriores.
REQ-016-03: Em caso de incompatibilidade, o sistema deve notificar o usuário ou administrador com uma mensagem clara.

## Escopo
- Adição de campo `version` em estrutura de sessão.
- Implementação de mecanismo de compatibilidade entre versões.

## Critérios observáveis
Dado: Uma sessão criada em versão 1.0.
Quando: Ela é lida por uma instância que suporta versão 2.0.
Então: A sessão deve ser lida com sucesso e o sistema deve notificar a versão original da sessão.