# database.py
import sqlite3
from typing import List, Tuple

DB_NAME = "ranking.db"

# ------------------ CONEXÃO ------------------

def _conectar():
    """Cria conexão com o banco SQLite."""
    return sqlite3.connect(DB_NAME)

def criar_tabelas():
    """Cria as tabelas necessárias (usuarios e ranking)."""
    conn = _conectar()
    cur = conn.cursor()

    # tabela de usuários
    cur.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            usuario TEXT PRIMARY KEY,
            senha TEXT NOT NULL
        )
    """)

    # tabela de ranking
    cur.execute("""
        CREATE TABLE IF NOT EXISTS ranking (
            usuario TEXT PRIMARY KEY,
            pontos INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY(usuario) REFERENCES usuarios(usuario)
        )
    """)

    conn.commit()
    conn.close()

# ------------------ FUNÇÕES DE USUÁRIOS ------------------

def cadastrar(usuario: str, senha: str) -> bool:
    """
    Cadastra novo usuário.
    Retorna True se sucesso, False se já existe.
    """
    conn = _conectar()
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO usuarios (usuario, senha) VALUES (?, ?)", (usuario, senha))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        # usuário já existe
        return False
    finally:
        conn.close()

def autenticar(usuario: str, senha: str) -> bool:
    """
    Verifica se usuário e senha estão corretos.
    Retorna True se válido, False caso contrário.
    """
    conn = _conectar()
    cur = conn.cursor()
    cur.execute("SELECT 1 FROM usuarios WHERE usuario = ? AND senha = ?", (usuario, senha))
    resultado = cur.fetchone()
    conn.close()
    return resultado is not None

# ------------------ FUNÇÕES DE RANKING ------------------

def salvar_pontuacao(usuario: str, pontos: int):
    """
    Salva ou atualiza a pontuação final do usuário.
    Deve ser chamado apenas quando o usuário terminar todas as redações.
    """
    if not isinstance(pontos, int):
        raise ValueError("pontos deve ser inteiro")
    if pontos < 0:
        pontos = 0

    conn = _conectar()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO ranking (usuario, pontos)
        VALUES (?, ?)
        ON CONFLICT(usuario) DO UPDATE SET pontos = excluded.pontos
    """, (usuario, pontos))
    conn.commit()
    conn.close()

def ranking() -> List[Tuple[str, int]]:
    """
    Retorna lista de (usuario, pontos) ordenada por pontuação decrescente.
    """
    conn = _conectar()
    cur = conn.cursor()
    cur.execute("""
        SELECT usuario, pontos
        FROM ranking
        ORDER BY pontos DESC, usuario ASC
    """)
    dados = cur.fetchall()
    conn.close()
    return dados

def limpar_usuario(usuario: str):
    """Remove um usuário específico do ranking (útil para testes)."""
    conn = _conectar()
    cur = conn.cursor()
    cur.execute("DELETE FROM ranking WHERE usuario = ?", (usuario,))
    conn.commit()
    conn.close()

def limpar_tudo():
    """Apaga todos os registros do ranking (cuidado!)."""
    conn = _conectar()
    cur = conn.cursor()
    cur.execute("DELETE FROM ranking")
    conn.commit()
    conn.close()

# garante que as tabelas existam ao importar o módulo
criar_tabelas()



