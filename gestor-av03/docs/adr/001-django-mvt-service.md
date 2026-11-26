# ADR 001 — Django, MVT e camada de Service

**Status:** adotado para a fundação.

## Contexto

A AV03 pede orientação a objetos, persistência e documentação. A orientação de sala pede MVT com uma camada de Service para as regras do GESTOR.

## Decisão

Usar Django em Python. As views fazem o tratamento HTTP, os templates montam a interface e os modelos representam os dados. Os serviços ficam no app de portaria e aplicam as regras de negócio. A persistência usa o Django ORM e migrations com SQLite no ambiente local.

## Consequências

Uma regra de cadastro pode ser chamada por outras entradas da aplicação. Mudanças de esquema têm versões por meio de migrations. O banco local facilita a instalação e pode ser reavaliado quando a equipe conhecer o volume simultâneo de acessos. As integrações físicas dependerão de contratos dos equipamentos.
