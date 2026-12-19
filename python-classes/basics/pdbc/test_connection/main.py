import mysql.connector
connection  = None
try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="Root#123",
        database="condb"
    )
    if connection.is_connected():
      cursor = connection.cursor()
      sql = "insert into user(name,age,contact) values('A',30,'9009111222')"
      cursor.execute(sql)
      connection.commit()
      print("Operation is success...")
      

except mysql.connector.Error as e:
    if connection is None and connection.is_connected():
        connection.rollback()
        
finally:
    if connection is not None and connection.is_connected():
        connection.close()    