import sqlite3

# Exemplo de código vulnerável a SQL Injection (apenas para laboratório)
def login_vulneravel(usuario, senha):
    conn = sqlite3.connect("lab.db")
    cursor = conn.cursor()
    query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"
    cursor.execute(query)
    return cursor.fetchone()

# Exemplo corrigido utilizando consulta parametrizada (Prepared Statement)
def login_seguro(usuario, senha):
    conn = sqlite3.connect("lab.db")
    cursor = conn.cursor()
    query = "SELECT * FROM usuarios WHERE username = ? AND password = ?"
    cursor.execute(query, (usuario, senha))
    return cursor.fetchone()
