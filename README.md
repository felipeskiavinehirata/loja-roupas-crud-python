# Loja de Roupas – CRUD em Python com MySQL

Projeto desenvolvido para a disciplina de Banco de Dados, com foco em modelagem (DER/DR) e implementação de um CRUD conectado ao MySQL.

## 🎯 Objetivo

Simular o sistema de uma **loja de roupas**, permitindo o cadastro e gerenciamento de clientes (e futuramente produtos e pedidos), utilizando:

- Banco de dados relacional (MySQL)
- Python para implementação do CRUD
- Boas práticas de organização de código e uso de variáveis de ambiente (`.env`)

---

## 🗄️ Banco de Dados

Banco utilizado: **MySQL**

Nome do schema: `loja_roupas_db`

Tabelas principais:

- `Cliente`
- `Categoria`
- `Produto`
- `Pedido`
- `Item_Pedido`

O script de criação do banco (Projeto Físico) inclui:

- `CREATE DATABASE ...`
- `CREATE TABLE ...` com chaves primárias e estrangeiras
- `INSERT INTO ...` com dados de exemplo

> Esses scripts estão descritos no trabalho escrito (Word/PDF) e foram executados previamente no MySQL Workbench.

---

## 🧩 Estrutura do projeto

```text
loja-roupas-crud-python/
├── app.py              # Arquivo principal, contém o menu do sistema
├── db.py               # Responsável pela conexão com o banco (MySQL)
├── crud_clientes.py    # Funções de CRUD para a entidade Cliente
├── .gitignore          # Arquivos e pastas ignorados pelo Git
└── (não versionado) .env   # Configurações sensíveis do banco (host, user, senha, etc.)
