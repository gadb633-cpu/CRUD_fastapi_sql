import mysql.connector as sql

def connection_to_db():
    connection = sql.Connect(
        host="localhost",
        port=3306,
        user="root",
        password="kodkod",
        database="store_db",
        use_pure=True)
    return connection

def sql_query(query,tuple_query=None,commit=True):
    con = connection_to_db()
    try:
        cursor = con.cursor(dictionary=True)
        if tuple_query != None:
            cursor.execute(query,tuple_query)
        else:
            cursor.execute(query)
        if commit:
            con.commit()
        return cursor.lastrowid
    finally:
        con.close()

def select_query(query,tuple_query=None,commit=True):   
    con = connection_to_db()
    try:
        cursor = con.cursor(dictionary=True)
        if tuple_query != None:
            cursor.execute(query,tuple_query)
        else:
            cursor.execute(query)
        if commit:
            con.commit()
        return cursor.fetchall()
    finally:
        con.close()


create_table = '''CREATE TABLE IF NOT EXISTS products(
    id int NOT NULL AUTO_INCREMENT PRIMARY KEY ,
    name VARCHAR(255) NOT NULL,
    description VARCHAR(255) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    quantity INT NOT NULL,
    category VARCHAR(50) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) COMMENT '';''' 
  
sql_query(create_table)