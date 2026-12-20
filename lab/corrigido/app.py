"""Versão corrigida do app de laboratório.

Correções em relação a lab/vulneravel/app.py:
  1. Consulta parametrizada: o comando SQL e os dados seguem separados.
  2. Senhas guardadas com hash (scrypt) e sal, nunca em texto puro.
  3. Comparação de hash em tempo constante.
"""
import hashlib
import hmac
import os
import sqlite3


def _hash(senha, sal):
    return hashlib.scrypt(senha.encode("utf-8"), salt=sal, n=2**14, r=8, p=1)


def _inserir_usuario(conn, usuario, senha, papel):
    sal = os.urandom(16)
    conn.execute(
        "INSERT OR IGNORE INTO usuarios (usuario, senha_hash, sal, papel) VALUES (?, ?, ?, ?)",
        (usuario, _hash(senha, sal), sal, papel),
    )


def criar_banco(caminho=":memory:"):
    conn = sqlite3.connect(caminho)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS usuarios ("
        "id INTEGER PRIMARY KEY, usuario TEXT UNIQUE NOT NULL, "
        "senha_hash BLOB NOT NULL, sal BLOB NOT NULL, papel TEXT NOT NULL)"
    )
    _inserir_usuario(conn, "admin", "S3nh4-Lab!", "admin")
    _inserir_usuario(conn, "ana", "ana-lab-123", "aluno")
    conn.commit()
    return conn


def login(conn, usuario, senha):
    """Retorna (usuario, papel) se o login for válido, ou None."""
    linha = conn.execute(
        "SELECT usuario, papel, senha_hash, sal FROM usuarios WHERE usuario = ?",
        (usuario,),
    ).fetchone()
    if linha is None:
        _hash(senha, os.urandom(16))  # gasta tempo parecido, para não revelar se o usuário existe
        return None
    usuario_db, papel, senha_hash, sal = linha
    if hmac.compare_digest(_hash(senha, sal), senha_hash):
        return (usuario_db, papel)
    return None


def main():
    conn = criar_banco()
    print("Login (versão corrigida)")
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    resultado = login(conn, usuario, senha)
    if resultado:
        print(f"Bem-vindo, {resultado[0]} (papel: {resultado[1]})")
    else:
        print("Usuário ou senha inválidos")


if __name__ == "__main__":
    main()
