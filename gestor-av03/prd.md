# PRD — GESTOR

## Objetivo e escopo

Sistema web acadêmico para controle de entrada e saída de alunos na portaria escolar. O administrador gerencia alunos, usuários e referências faciais. O operador acompanha as tentativas, registra saídas antecipadas e consulta o histórico. O produto prevê câmera, reconhecimento facial e controlador da catraca pela rede institucional. Notificações e operação offline ficam fora do escopo.

## Requisitos funcionais
### RF001 - Cadastro de alunos

Prioridade: Essencial

Objetivo: Permitir o cadastro, a consulta, a edição e a alteração de status dos alunos da instituição.

Dados e funcionalidades:

Matrícula (String, único, varchar (10), obrigatório).

Nome completo (string, varchar (120), obrigatório).

Curso ou série (String, varchar (80), obrigatório).

Turma (String, varchar (10), obrigatório).

Turno (String, Enum - manhã, tarde ou noite, obrigatório).

Status (Boolean - ativo ou inativo, obrigatório).

Regras de negócio:

1. O sistema não permitirá matrículas duplicadas.
2. Os campos obrigatórios deverão ser preenchidos.
3. O administrador poderá cadastrar, consultar e editar alunos.
4. Alunos inativos não poderão ter o acesso autorizado.
5. A desativação deverá ser feita pela alteração do status, sem necessidade de excluir o histórico de acessos.
### RF002 - Cadastro e acesso de usuários

Prioridade: Essencial

Objetivo: Permitir que funcionários autorizados acessem o sistema conforme seu perfil.

Dados e funcionalidades:

Nome completo (String, varchar (120), Obrigatório).

E-mail (String, varchar (120), obrigatório e único).

Senha (String, mín (8 caracteres).

Perfil (String, enum - administrador ou operador, obrigatório).

Status (Boolean - ativo ou inativo).

Regras de negócio:

1. O usuário deverá realizar login para acessar as funcionalidades internas.
2. O administrador poderá cadastrar e gerenciar usuários.
3. O operador poderá acompanhar as tentativas de acesso, registrar saídas antecipadas e consultar históricos.
4. Usuários inativos não poderão entrar no sistema.
5. O sistema deverá oferecer a opção de encerrar a sessão.
### RF003 - Reconhecimento facial

Prioridade: Essencial

Objetivo: Identificar o aluno pela câmera da portaria e enviar o resultado ao controle da catraca.

Dados e funcionalidades:

Cadastro facial: matrícula (String, até 10 caracteres, obrigatória) e referência facial protegida, vinculada ao aluno.

Captura: identificador da câmera (String), data e hora (DateTime) e resultado da comparação facial.

Tela da portaria: nome e matrícula, quando identificados, resultado e motivo da recusa ou falha.

Regras de negócio:

1. O administrador autenticado deverá localizar o cadastro pela matrícula e capturar ou atualizar a referência facial. O sistema deverá recusar a captura de cadastro quando a imagem não permitir a identificação.
2. Na portaria, a câmera deverá capturar a face apresentada e o sistema de reconhecimento deverá compará-la com as referências cadastradas. O sistema deverá verificar se a imagem tem qualidade suficiente e se a captura corresponde a uma pessoa presente.
3. A identificação só será válida se houver uma única correspondência acima do limiar de confiança configurado e se o aluno estiver ativo. O sistema deverá vincular o resultado à tentativa em andamento.
4. Se não houver correspondência confiável, houver mais de um rosto, o aluno estiver inativo ou a verificação falhar, o acesso será negado. A tela deverá informar o motivo e permitir nova tentativa quando aplicável.
5. A aplicação deverá enviar ao RF004 o identificador da tentativa, a matrícula quando identificada e o resultado da validação. Em caso de câmera indisponível, deverá sinalizar a falha ao operador, sem emitir autorização.
6. A tentativa e o motivo da negativa, quando houver, deverão compor o registro único de acesso previsto no RF004. O acesso às referências faciais deverá ser restrito aos perfis autorizados e o histórico deverá guardar os dados da tentativa sem incluir a imagem capturada.
### RF004 - Controle da catraca

Prioridade: Essencial

Objetivo: Controlar a catraca física e confirmar a passagem de entrada ou saída.

Dados e funcionalidades:

Controlador da catraca: identificador do equipamento (String), identificador da tentativa (String) e sentido autorizado (Enum: entrada ou saída).

Estado do equipamento (Enum: bloqueada, liberada ou indisponível) e confirmação do sensor de passagem (Boolean).

Tela da portaria: estado da catraca, resultado da tentativa e motivo da recusa ou falha.

Regras de negócio:

1. O GESTOR deverá enviar uma autorização por tentativa válida, no sentido solicitado, após confirmação de aluno ativo pelo RF003 ou de saída antecipada pelo RF005. A catraca deverá permanecer bloqueada quando a autorização for negada.
2. O GESTOR só deverá apresentar a catraca como liberada após confirmação do controlador. Se o equipamento estiver indisponível ou não responder no prazo configurado, deverá informar o operador e registrar a falha, sem contabilizar uma passagem.
3. A autorização deverá valer para uma única passagem, dentro de uma janela de tempo configurada. A passagem só será confirmada quando o sensor indicar movimento no sentido autorizado.
4. Após a passagem ou o fim da janela sem confirmação, a catraca deverá retornar ao estado bloqueado. Comandos ou respostas repetidos com o mesmo identificador não deverão liberar outra passagem nem duplicar o registro.
5. O sistema deverá registrar cada tentativa com data, hora, matrícula quando identificada, sentido, resultado e motivo de recusa ou falha. O histórico deverá distinguir uma autorização sem passagem de uma entrada ou saída confirmada.
### RF005 - Registro de saída antecipada

Prioridade: Essencial

Objetivo: Permitir o registro de uma saída realizada antes do horário habitual do aluno.

Dados e funcionalidades:

Matrícula do aluno (String, único, varchar (10), obrigatório).

Nome do responsável pela retirada (String, varchar (120), obrigatório).

CPF do responsável (String, único, varchar(14) obrigatório).

Motivo da saída (String, varchar (300), Obrigatório).

Observação (String, varchar (300), opcional).

Data e horário preenchidos automaticamente.

Regras de negócio:

1. O operador deverá selecionar um aluno cadastrado.
2. O sistema deverá registrar o motivo da saída e os dados informados pelo operador.
3. Após a confirmação do registro, o sistema deverá solicitar ao controlador a liberação da catraca no sentido de saída e aguardar a confirmação da passagem, conforme o RF004.
4. A ocorrência deverá ficar disponível para consulta no histórico.
### RF006 - Consulta de histórico de acessos

Prioridade: Essencial

Objetivo: Permitir a consulta dos registros de entrada, saída e tentativas de acesso.

Dados e funcionalidades:

Nome do aluno (String, varchar (120), obrigatório).

Matrícula (String, único, varchar (10), obrigatório).

Data e horário (String, date).

Tipo de movimentação (String, enum- entrada ou saída).

Resultado: permitido ou negado.

Motivo do bloqueio, quando houver.

Regras de negócio:

1. O usuário poderá consultar os registros disponíveis conforme seu perfil.
2. O sistema deverá permitir pesquisa por nome ou matrícula.
3. O sistema deverá permitir filtro por período.
4. O sistema deverá permitir filtro por tipo de movimentação e resultado.
5. Os registros deverão ser apresentados em ordem cronológica, preferencialmente do mais recente para o mais antigo.

## Requisitos não funcionais

- **[RNF001]** — Usabilidade | A interface deverá ser simples, organizada e intuitiva para os usuários. | Essencial

- **[RNF002]** — Compatibilidade | O sistema deverá funcionar em navegadores modernos. | Essencial

- **[RNF003]** — Desempenho | As operações deverão apresentar respostas rápidas, sem demora perceptível durante o uso normal. | Importante

- **[RNF004]** — Infraestrutura | A aplicação deverá comunicar-se com o sistema de câmeras e o controlador da catraca pela rede da instituição, detectar indisponibilidade e exibir o estado da conexão na tela da portaria. | Essencial

- **[RNF005]** — Armazenamento | Os dados de alunos, usuários e movimentações deverão ser armazenados em banco de dados. | Essencial

- **[RNF006]** — Manutenção | O sistema deverá permitir correções e alterações nos cadastros por usuários autorizados. | Importante

## Requisitos de segurança

- **[RS001]** — Acesso de pessoas não autorizadas. | Exigir autenticação por e-mail e senha.

- **[RS002]** — Usuário acessar funções não permitidas. | Restringir funcionalidades conforme o perfil de administrador ou operador.

- **[RS003]** — Exposição de senhas. | Armazenar senhas utilizando mecanismo seguro de proteção, como hash.

- **[RS004]** — Alteração indevida de registros. | Restringir operações de cadastro e edição aos perfis autorizados e preservar os registros de movimentação.

## Questões para validar

- No RF005, matrícula e CPF aparecem como únicos. Confirmar o alcance dessa regra antes de implementar, pois um mesmo aluno ou responsável pode participar de retiradas em dias distintos.
- O RF004 exige distinguir autorização sem passagem de passagem confirmada. O modelo inclui esses resultados, além de negativa e falha, para uso na consulta prevista no RF006.
- O RF006 prevê nome e matrícula no histórico. Tentativas sem identificação, previstas no RF004, serão exibidas como tal.
- Validar metas mensuráveis de desempenho e parâmetros da integração física quando os equipamentos forem definidos.
