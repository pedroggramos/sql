for row in cursor.fetchall():
    # _id = row[0]
    # name = row[1]
    # weight = row[2]
    # print(_id, name, weight)
    _id, name, weight = row
    print(row)