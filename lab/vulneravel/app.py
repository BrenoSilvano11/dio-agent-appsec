"""APP DE LABORATÓRIO, DELIBERADAMENTE VULNERÁVEL.

Serve apenas para estudo, em máquina própria, com dados fictícios.
Não use este código em produção.

Problemas intencionais (para o agente encontrar):
  1. O SQL é montado juntando o texto digitado (injeção de SQL).
  2. As senhas ficam em texto puro no banco.
"""
import sqlite3


def criar_banco(caminho=":memory:"):
    conn = sqlite3.connect(caminho)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS usuarios ("
        "id INTEGER PRIMARY KEY, usuario TEXT UNIQUE NOT NULL, "
        "senha TEXT NOT NULL, papel TEXT NOT NULL)"
    )
    conn.execute("INSERT OR IGNORE INTO usuarios (usuario, senha, papel) VALUES ('admin', 'S3nh4-Lab!', 'admin')")
    conn.execute("INSERT OR IGNORE INTO usuarios (usuario, senha, papel) VALUES ('ana', 'ana-lab-123', 'aluno')")
    conn.commit()
    return conn


def login(conn, usuario, senha):
    """Retorna (usuario, papel) se o login for válido, ou None."""
    consulta = (
        "SELECT usuario, papel FROM usuarios "
        "WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
    )
    return conn.execute(consulta).fetchone()


def main():
    conn = criar_banco()
    print("Login (app de laboratório vulnerável)")
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    resultado = login(conn, usuario, senha)
    if resultado:
        print(f"Bem-vindo, {resultado[0]} (papel: {resultado[1]})")
    else:
        print("Usuário ou senha inválidos")


if __name__ == "__main__":
    main()
