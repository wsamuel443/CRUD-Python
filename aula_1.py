import sqlite3


# cria o banco de dados
conexao = sqlite3.connect("empresa.db")
#objeto para anviar e receber dados do banco
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes( 
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL, 
    idade INTEGER NOT NULL,
    email VARCHAR(80) UNIQUE
);            
""")

#cursor.execute("INSERT INTO clientes (name, idade, email) VALUES(?,?,?)", 
 #              ("Alice", 30, "alice@gmail.com"))

#cursor.execute("INSERT INTO clientes (name, idade, email) VALUES('Alice', 30, 'alice@hotmail.com')")

#cursor.execute("INSERT INTO clientes VALUES(null, 'Joao', 21, 'joao@hotmail.com')")

cursor.execute("""
INSERT INTO clientes(name, idade, email) VALUES
               ('Maria', 19, 'maria@outlook.com'),
               ('Bob', 26, 'bob@outlook.com'),
               ('Eva', 27, 'eva@gmail.com')
""")

conexao.commit()
conexao.close()

