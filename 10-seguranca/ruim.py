import sqlite3

def criar_usuario(nome, senha):
    conn = sqlite3.connect("usuarios_inseguro.db")
    conn.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)")
    conn.execute(f"INSERT INTO users VALUES ('{nome}', '{senha}')")
    conn.commit()
    conn.close()
    print("Usuário criado.")

def autenticar(nome, senha):
    conn = sqlite3.connect("usuarios_inseguro.db")
    query = f"SELECT * FROM users WHERE username='{nome}' AND password='{senha}'"
    resultado = conn.execute(query).fetchone()
    conn.close()
    if resultado:
        print("Login bem-sucedido!")
        return True
    else:
        user = sqlite3.connect("usuarios_inseguro.db").execute(
            f"SELECT * FROM users WHERE username='{nome}'"
        ).fetchone()
        if user:
            print("Senha incorreta.")
        else:
            print("Usuário não encontrado.")
        return False


criar_usuario("admin", "1234")
autenticar("admin", "1234")
autenticar("admin", "' OR '1'='1")
