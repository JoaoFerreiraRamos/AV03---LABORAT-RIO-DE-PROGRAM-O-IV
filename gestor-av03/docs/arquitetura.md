# Arquitetura do GESTOR

A aplicação usa Django com Python, MVT, camada de Service e Django ORM. O banco inicial é SQLite para execução local. As decisões estão no [ADR 001](adr/001-django-mvt-service.md) e os requisitos no [PRD](../prd.md).

| Componente | Responsabilidade |
|---|---|
| Configuração e URLs | Definem autenticação, banco, middleware e roteamento. |
| View | Recebe a requisição, valida o formulário e chama o serviço. |
| Service | Aplica autorização, valida regras e coordena o acesso aos modelos. |
| Model e ORM | Representam entidades, relacionamentos e operações sobre o banco. |
| Template | Exibe dados, mensagens e formulários. |

## Fluxo de uma requisição

1. O administrador envia o formulário de aluno para `POST /alunos/`.
2. O Django verifica a sessão e o token CSRF e encaminha a requisição à view.
3. A view valida os campos no formulário e chama `CadastroService.salvar_aluno`.
4. O serviço verifica o perfil, valida o modelo e grava com o ORM em uma transação.
5. A view redireciona o navegador para a listagem. Em caso de erro, renderiza o formulário com a mensagem.

## Pontos de POO para a apresentação

- **Encapsulamento** — `CadastroService` concentra a autorização e as regras de gravação. O modelo `Usuario` usa `set_password` para gerenciar a representação da senha.
- **Abstração** — as views chamam métodos de negócio sem construir SQL.
- **Herança** — `Usuario` estende `AbstractUser` e as views de alunos e usuários estendem `CadastroView`.
- **Polimorfismo** — `CadastroView` executa o mesmo fluxo com formulários, modelos e métodos de gravação específicos para cada tipo de cadastro.
