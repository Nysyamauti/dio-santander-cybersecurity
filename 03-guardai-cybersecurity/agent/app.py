import sqlite3


def create_login(user: str, password: str) -> str:
    connection = sqlite3.connect("database.db")
    try:
        result = connection.execute(
            "SELECT 1 FROM users WHERE username = ? AND password = ? LIMIT 1",
            (user, password),
        ).fetchone()
    finally:
        connection.close()

    return "Access Granted!" if result else "Access Denied!"

# Prompt example usage for Hermes:
'''
Atue como especialista em AppSec. Analise o arquivo app.py, encontre a falha de segurança, explique como ela pode ser explorada, 
cite a técnica correspondente do MITRE ATT&CK e reescreva o código de forma segura.
'''
    