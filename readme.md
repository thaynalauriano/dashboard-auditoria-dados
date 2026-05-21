# 📊 Painel de Governança e Auditoria de Dados

Este é um Dashboard interativo de segurança e conformidade desenvolvido em **Python**, **Streamlit** e **SQL (SQLite)**. O objetivo do projeto é simular um cenário real de auditoria onde o analista de segurança ou compliance precisa avaliar a integridade, qualidade e vulnerabilidade dos dados cadastrados de usuários de um sistema.

## 🚀 Funcionalidades
- **Integração com Banco de Dados Relacional:** Conexão direta com SQLite via Python para carregar e manipular registros reais através de queries SQL (`SELECT`).
- **Métricas de Risco em Tempo Real:** Cards informativos com contagem automatizada de usuários cadastrados, credenciais vazadas e senhas consideradas fracas.
- **Filtros Dinâmicos de Compliance:** Interface com barra lateral que permite ao auditor filtrar toda a base de dados instantaneamente por nível de criticidade das senhas.
- **Gráficos de Análise de Risco:** Geração automática de gráficos de barras para mapear a distribuição de força das senhas na base.
- **Validador de Integridade (Data Quality) com Regex:** Um motor de Expressões Regulares (`re`) varre o banco de dados e aponta em um relatório de inconsistências quais e-mails estão mal formatados ou incompletos.

## 📁 Estrutura do Projeto
```text
dashboard-auditoria-dados/
├── app.py             # Interface visual e lógica do Dashboard (Streamlit)
├── database.py        # Criação do banco de dados e população de dados simulados
├── .gitignore         # Proteção para ignorar arquivos locais e ambientes virtuais
└── README.md          # Documentação principal do projeto