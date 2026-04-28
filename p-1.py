import _mysql_connector
import mysql.connector

# Estabelece a conexão com o servidor
conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="210895jv"
)

# O cursor é quem executa os comandos SQL
cursor = conexao.cursor()

# Cria o banco de dados
cursor.execute("CREATE DATABASE IF NOT EXISTS clinica_psicologia")

# Avisa ao MySQL que vamos usar esse banco agora
cursor.execute("USE clinica_psicologia")


# Cria a tabela para o site do psicólogo
cursor.execute("""
    CREATE TABLE IF NOT EXISTS clinica_psicologia (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nome_paciente VARCHAR(100),
        idade INT,
        data_sessao DATE
    )
""")
conexao.commit()


nome=input("nome")
data=input("data da sessão")
idade=int(input("idade"))
cursor.execute(  "SELECT * FROM clinica_psicologia;")
resultados=cursor.fetchall()
 
sql = "INSERT INTO agendamentos (nome_paciente, idade, data_sessao) VALUES (%s, %s, %s)"


try:
    valores = (nome, idade, data)
    cursor.execute(sql, valores)
    conexao.commit()
    print("\n✅ Agendamento salvo!")
except mysql.connector.Error as err:
    print(f"\n❌ Erro no MySQL: {err}")

# 5. Consulta
cursor.execute("SELECT * FROM agendamentos")
for linha in cursor.fetchall():
    print(linha)
# 6. delete
id_para_deletar = input("Digite o ID do agendamento que deseja excluir: ")

sql = "DELETE FROM agendamentos WHERE id = %s"
valor = (id_para_deletar,) # A vírgula é necessária para indicar que é uma tupla
cursor.execute(sql, (id_para_deletar,))

conexao.commit()

cursor.close()
conexao.close()
