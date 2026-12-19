import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing

DB_PATH = "banco_de_dados.db"
ITERACOES_PBKDF2 = 600_000
TAMANHO_SALT = 16


def gerar_hash_senha(senha):
    """Gera um hash PBKDF2 para armazenar no campo password_hash."""
    if not isinstance(senha, str):
        raise TypeError("A senha deve ser texto.")

    salt = secrets.token_bytes(TAMANHO_SALT)
    digest = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, ITERACOES_PBKDF2
    )
    return f"pbkdf2_sha256${salt.hex()}${digest.hex()}"


def verificar_senha(senha, hash_armazenado):
    """Compara senha com hash no formato produzido por gerar_hash_senha."""
    if not isinstance(senha, str) or not isinstance(hash_armazenado, str):
        return False

    try:
        algoritmo, salt_hex, digest_hex = hash_armazenado.split("$")
        salt = bytes.fromhex(salt_hex)
        digest_armazenado = bytes.fromhex(digest_hex)
    except ValueError:
        return False

    if (
        algoritmo != "pbkdf2_sha256"
        or len(salt) != TAMANHO_SALT
        or len(digest_armazenado) != 32
    ):
        return False

    digest_calculado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, ITERACOES_PBKDF2
    )
    return hmac.compare_digest(digest_calculado, digest_armazenado)


def fazer_login(usuario, senha):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    # O banco deve armazenar hashes no campo password_hash, nunca senhas puras.
    with closing(sqlite3.connect(DB_PATH)) as conexao:
        resultado = conexao.execute(
            "SELECT password_hash FROM usuarios WHERE username = ?",
            (usuario,),
        ).fetchone()

    if resultado and verificar_senha(senha, resultado[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."
