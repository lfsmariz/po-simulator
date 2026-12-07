# SPEC-015: Políticas de sessão por perfil com validação em tempo real de permissões

## RESUMO
Implementar validação de permissões de sessão baseada em políticas definidas por perfil ou tenant.

## SPEC-015-01: Validação de permissões em tempo real
REQ-015-01-01: Todas as requisições protegidas devem verificar se a sessão tem permissões compatíveis com o perfil ou tenant associado.
REQ-015-01-02: A validação deve ser feita antes da execução de qualquer operação de negócio.

## SPEC-015-02: Configuração dinâmica de políticas
REQ-015-02-01: Perfil ou tenant deve definir quais recursos e ações são permitidos dentro de uma sessão.
REQ-015-02-02: As políticas devem ser atualizáveis em tempo real sem interrupção de sessões ativas.

## ESCOPO
A funcionalidade se aplica a todas as sessões protegidas e respeita as garantias vigentes.

## CRITÉRIOS OBSERVÁVEIS
Dado: Sessão associada a um perfil ou tenant.
Quando: Uma requisição protegida é feita.
Então: A sessão é validada contra as políticas do perfil ou tenant associado antes da execução da ação.