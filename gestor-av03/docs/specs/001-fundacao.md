# Spec 001 — Fundação

Configuração em `config/`, app em `portaria/`, documentação em `docs/`. A autenticação usa sessão e e-mail. A aplicação carrega a chave de ambiente quando configurada, usa fuso de Maceió e executa localmente com SQLite.

| Modelo | Dados e restrições principais |
|---|---|
| Aluno | Matrícula única, nome, curso/série, turma, turno e status. |
| Usuário | Nome, e-mail único normalizado, hash de senha, perfil e status. |
| Movimentação | UUID único, aluno opcional, operador, data e hora, sentido, resultado e motivo. O vínculo protege os registros de histórico. |

Critérios de aceite da fundação

- Aplicar as migrations em um banco vazio e criar o administrador.
- Permitir login por e-mail e logout. Recusar login de usuário inativo.
- Permitir cadastro e edição administrativa de alunos e usuários. Rejeitar matrícula e e-mail duplicados e aplicar o mínimo de oito caracteres na criação de senha.
- Consultar movimentações persistidas e filtrar por nome ou matrícula, período, sentido e resultado.
