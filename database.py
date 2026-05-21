import sqlite3
import os

DB_NAME = "auditoria.db"

def conectar_banco():
    """Cria a conexão com o banco de dados SQLite."""
    return sqlite3.connect(DB_NAME)

def inicializar_banco():
    """Cria as tabelas e insere dados simulados de auditoria se o banco estiver vazio."""
    # Verifica se o banco já existe para não ficar duplicando os dados toda vez
    if os.path.exists(DB_NAME):
        return

    conexao = conectar_banco()
    cursor = conexao.cursor()

    print("[+] Criando tabela de usuários para auditoria...")
    
    # 1. Criação da Tabela usando SQL puro
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL,
            senha_hash TEXT NOT NULL,
            nivel_senha TEXT NOT NULL,  -- 'FRACA', 'MEDIA', 'FORTE'
            dados_vazados INTEGER DEFAULT 0 -- 0 para Não, 1 para Sim
        )
    """)

    # 2. Dados Simulados (com falhas de governança propositais)
    usuarios_simulados = [
        ("Thayná Lauriano", "thaynalauriano@gmail.com", "hash_forte_123", "FORTE", 0),
        ("Carlos Silva", "carlos.silva@outlook", "123456", "FRACA", 1), # E-mail inválido e senha fraca
        ("Ana Souza", "ana.souza@empresa.com", "admin_senha", "FRACA", 0), # Senha fraca
        ("Roberto Santos", "roberto.santos@gmail.com", "hash_seguro_abc", "FORTE", 1), # Dados vazados na Dark Web
        ("Mariana Lima", "mariana_lima@", "senha_media_88", "MEDIA", 0), # E-mail quebrado/incomple mudei
        ("Admin Local", "admin@sistema.com", "root", "FRACA", 1) # Totalmente vulnerável
    ]

    # 3. Inserindo os dados com SQL
    cursor.executemany("""
        INSERT INTO usuarios (nome, email, senha_hash, nivel_senha, dados_vazados)
        VALUES (?, ?, ?, ?, ?)
    """, usuarios_simulados)

    # Salva as alterações e fecha a conexão
    conexao.commit()
    conexao.close()
    print("[+] Banco de dados inicializado com sucesso e populado!")

if __name__ == "__main__":
    inicializar_banco()