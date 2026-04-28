import mysql.connector

# Conecta
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="210895jv",
    database="clinica_psicologia"
)
cursor = db.cursor()

# 1. Insere um teste
cursor.execute("INSERT INTO agendamentos (nome_paciente, data_sessao) VALUES ('Teste Sistema', '2026-04-28')")
db.commit() 

# 2. Busca na hora
cursor.execute("SELECT * FROM agendamentos")
resultado = cursor.fetchall()

if not resultado:
    print("A lista continua vazia. Verifique se a tabela existe!")
else:
    for linha in resultado:
        print(f"Encontrado: {linha}")

db.close()