import sqlite3
from main import DB_FILE, TABLE_NAME



conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()


# SELECT
cursor.execute(f'SELECT * FROM {TABLE_NAME}')
# cursor.execute(f'SELECT * FROM {TABLE_NAME} WHERE id=2')
# row = cursor.fetchone()
# print(row)

# Valores em varáveis
# _id, name, weight = row
# print(_id, name, weight)


cursor.execute(f'SELECT * FROM {TABLE_NAME}') #NECESSÁRIO OUTRO SELECT POIS O CURSOR 'ESGOTA'

for row in cursor.fetchall():
    # _id = row[0]
    # name = row[1]
    # weight = row[2]
    # print(_id, name, weight)
    _id, name, weight = row
    print(row)


cursor.close()
conn.close()