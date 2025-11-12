import sqlite3
from pathlib import Path

ROOT_DIR = Path(__file__).parent
DB_NAME = 'db.sqlite3'
DB_FILE = ROOT_DIR / DB_NAME
TABLE_NAME = 'customers'


connection = sqlite3.connect(DB_FILE)
cursor = connection.cursor()

#SQL

# CUIDADO COM ISSO(APAGA DADOS E REINICIA A CONTAGEM DO AUTOINCREMENT)

cursor.execute(f'DELETE FROM {TABLE_NAME}') #CUIDADo( TEM QUE TER WHERE )
cursor.execute(f'DELETE FROM sqlite_sequence WHERE name="{TABLE_NAME}"') #sequencia de ID
connection.commit()



# CRIAÇÃO DE TABELA SE NÃO EXISTIR

cursor.execute(
    f'CREATE TABLE IF NOT EXISTS {TABLE_NAME}('
    'ID INTEGER PRIMARY KEY AUTOINCREMENT,'
    'name TEXT,'
    'weight REAL'
    ')'
)
connection.commit()

# Registrar valores nas colunas da tabela ======================

# CUIDADO: MANEIRA ERRADA(risco de sql injection)

# cursor.execute(f'INSERT INTO {TABLE_NAME} (id, name, weight) VALUES (NULL, "Pedro Gabriel", 73.2)')#DEFININDO VALORES DIRETAMENTE

# -----------#USANDO CHAVES(risco pois irá mostrar o nome da chave)

# cursor.execute(sql, {'nome': "Joana", 'peso': 4})
sql = (f'INSERT INTO {TABLE_NAME} (name, weight) VALUES (:nome,:peso)') 
cursor.executemany(sql,(
    {'nome': "Joazino", 'peso': 3},
    {'nome': "Maria", 'peso': 3},
    {'nome': "Gabriella", 'peso': 3},
    {'nome': "Lucas", 'peso': 3},
))

# -----------


# sql = (f'INSERT INTO {TABLE_NAME} (name, weight) VALUES (?,?)') #OPÇÃO SEGURA CONTRA INJECTION
# cursor.execute(sql, ["Pedro", 50])
# cursor.executemany(sql, [["Pedro", 50],["Gabriella", 50], ["João", 60]]) #LISTA-------

# TUPLAS-------
# cursor.executemany(sql,
#                     (
#                         ("Pedro", 50), ("Gabriella", 50), ("João", 60)
#                     )
#                 )


connection.commit()

if __name__ == '__main__':

    print(sql)

    cursor.execute(f'DELETE FROM {TABLE_NAME} WHERE id = 3')
    cursor.execute(f'DELETE FROM {TABLE_NAME} WHERE id = 1')
    connection.commit()

    cursor.execute(f'UPDATE {TABLE_NAME} SET name="QUALQUER", weight=67.89 WHERE id = 2')



    cursor.execute(f'SELECT * FROM {TABLE_NAME}')
    for row in cursor.fetchall():
        _id, name, weight = row
        print(_id, name, weight)


    
    cursor.close()
    connection.close()