import hashlib
import hmac
import sqlite3
from contextlib import closing


def verificar_senha(senha_fornecida: str, hash_armazenado: str) -> bool:
    """
    Valida a senha contra um hash no formato:
    pbkdf2_sha256$<iteracoes>$<salt_hex>$<hash_hex>
    """
    if not isinstance(hash_armazenado, str):
        return False

    try:
        algoritmo, iteracoes_str, salt_hex, hash_esperado_hex = hash_armazenado.split("$")
        if algoritmo != "pbkdf2_sha256":
            return False
        iteracoes = int(iteracoes_str)
        salt = bytes.fromhex(salt_hex)
        hash_esperado = bytes.fromhex(hash_esperado_hex)
    except (ValueError, TypeError):
        return False

    hash_calculado = hashlib.pbkdf2_hmac(
        "sha256",
        senha_fornecida.encode("utf-8"),
        salt,
        iteracoes,
    )
    # compare_digest evita ataques de temporização (timing attacks)
    return hmac.compare_digest(hash_calculado, hash_esperado)


def fazer_login(usuario: str, senha: str) -> str:
    if (
        not isinstance(usuario, str)
        or not isinstance(senha, str)
        or not usuario
        or not senha
    ):
        return "Acesso Negado."

    # closing() garante o fechamento da conexão mesmo se ocorrer uma exceção
    with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
        cursor = conexao.cursor()

        # Query parametrizada: o ? separa o SQL dos dados do usuário
        # A vírgula em (usuario,) é obrigatória para criar uma tupla de 1 elemento
        cursor.execute(
            "SELECT password_hash FROM usuarios WHERE username = ?",
            (usuario,),
        )
        resultado = cursor.fetchone()

    if resultado and verificar_senha(senha, resultado[0]):
        return "Acesso Permitido!"

    return "Acesso Negado."