import sqlite3
import bcrypt
from pathlib import Path

DB_PATH = "usuarios_seguro.db"
MAX_LOGIN_ATTEMPTS = 5


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_db() -> None:
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                username      TEXT    NOT NULL UNIQUE,
                password_hash TEXT    NOT NULL
            )
        """)


def create_user(username: str, password: str) -> None:
    if not username or not password:
        raise ValueError("Usuário e senha não podem ser vazios.")

    password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    try:
        with get_connection() as conn:
            conn.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (username, password_hash),
            )
        print(f"Usuário '{username}' criado com sucesso.")
    except sqlite3.IntegrityError:
        raise ValueError(f"Usuário '{username}' já existe.")


def authenticate(username: str, password: str, attempt: int = 1) -> bool:
    if attempt > MAX_LOGIN_ATTEMPTS:
        print("Muitas tentativas. Tente novamente mais tarde.")
        return False

    with get_connection() as conn:
        row = conn.execute(
            "SELECT password_hash FROM users WHERE username = ?",
            (username,),
        ).fetchone()

    if row is None or not bcrypt.checkpw(password.encode(), row["password_hash"]):
        print("Credenciais inválidas.")
        return False

    print("Autenticação bem-sucedida.")
    return True


if __name__ == "__main__":
    initialize_db()

    create_user("admin", "senha_forte_2024!")
    authenticate("admin", "senha_forte_2024!")
    authenticate("admin", "senha_errada")
    authenticate("' OR '1'='1", "qualquer")
