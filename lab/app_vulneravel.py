import sqlite3

# AVISO: Código intencionalmente vulnerável apenas para estudo em laboratório.
# Nunca use concatenação de strings para montar consultas SQL em produção.


def login(usuario: str, senha: str) -> bool:
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()

    # Vulnerabilidade: SQL Injection por concatenação direta da entrada do usuário
    query = (
        "SELECT * FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )
    cursor.execute(query)
    resultado = cursor.fetchone()

    conn.close()
    return resultado is not None