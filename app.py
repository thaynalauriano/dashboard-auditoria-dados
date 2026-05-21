import streamlit as st
import sqlite3
import re

# 1. Configuração da página
st.set_page_config(
    page_title="Dashboard de Auditoria de Dados",
    page_icon="📊",
    layout="wide"
)

# 2. Função para buscar os dados do banco SQLite
def carregar_dados():
    conexao = sqlite3.connect("auditoria.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM usuarios")
    dados = cursor.fetchall()
    conexao.close()
    return dados

usuarios = carregar_dados()

# Padrão Regex para validar se um e-mail é legítimo (exige texto + @ + texto + . + texto)
PADRAO_EMAIL = r"^[\w\.-]+@[\w\.-]+\.\w+$"

# 3. Cabeçalho Principal
st.title("📊 Painel de Governança e Auditoria de Dados")
st.markdown("Analise a conformidade, segurança e integridade das credenciais armazenadas.")
st.write("---")

# 4. Criação dos Filtros na Barra Lateral (Sidebar)
st.sidebar.header("🎯 Filtros de Auditoria")
opcao_senha = st.sidebar.selectbox(
    "Filtrar por Força da Senha:",
    options=["Todos", "FRACA", "MEDIA", "FORTE"]
)

# 5. Métricas Gerais
total_usuarios = len(usuarios)
usuarios_vazados = sum(1 for u in usuarios if u[5] == 1)
senhas_fracas = sum(1 for u in usuarios if u[4] == "FRACA")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="Total de Usuários Cadastrados", value=total_usuarios)
with col2:
    st.metric(label="🚨 Casos de Dados Vazados", value=usuarios_vazados, delta="- Crítico", delta_color="inverse")
with col3:
    st.metric(label="⚠️ Usuários com Senha Fraca", value=senhas_fracas, delta="- Alerta", delta_color="off")

st.write("---")

# 6. Preparando os dados, aplicando filtros e validando e-mails
dados_formatados = []
emails_invalidos = []
contagem_senhas = {"FRACA": 0, "MEDIA": 0, "FORTE": 0}

for u in usuarios:
    nome_usuario = u[1]
    email_usuario = u[2]
    forca_senha = u[4]
    vazado = u[5]

    # Contabiliza para o gráfico
    contagem_senhas[forca_senha] += 1
    
    # Validação de qualidade do dado (Data Quality) usando Regex
    if not re.match(PADRAO_EMAIL, email_usuario):
        emails_invalidos.append({
            "ID": u[0],
            "Nome": nome_usuario,
            "E-mail Cadastrado": email_usuario,
            "Motivo do Alerta": "Formato de e-mail inválido ou incompleto ❌"
        })

    # Aplica o filtro da barra lateral para a tabela principal
    if opcao_senha == "Todos" or forca_senha == opcao_senha:
        dados_formatados.append({
            "ID": u[0],
            "Nome": nome_usuario,
            "E-mail": email_usuario,
            "Força da Senha": forca_senha,
            "Vazado na Dark Web?": "Sim 🔴" if vazado == 1 else "Não 🟢"
        })

# 7. Organizando a Tela: Gráfico e Tabela Principal
col_grafico, col_tabela = st.columns([1, 2])

with col_grafico:
    st.subheader("🛡️ Distribuição de Senhas")
    st.bar_chart(contagem_senhas)

with col_tabela:
    st.subheader(f"📋 Registros Filtrados ({opcao_senha})")
    st.dataframe(dados_formatados, use_container_width=True)

st.write("---")

# 8. NOVA SEÇÃO: Relatório de Auditoria de Qualidade de Dados
st.subheader("🕵️‍♂️ Relatório de Inconsistências (Data Quality)")

if emails_invalidos:
    st.warning(f"Foram encontradas {len(emails_invalidos)} credenciais fora das regras de governança da empresa:")
    # Exibe a tabela contendo apenas os erros encontrados pelo Regex
    st.dataframe(emails_invalidos, use_container_width=True)
else:
    st.success("Todos os e-mails estão em formatos válidos e seguem as normas de governança! 🎉")