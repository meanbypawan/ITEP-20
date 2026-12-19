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
      name = input("Enter user name : ")
      age = int(input("Enter user age : "))
      contact = input("Enter contact number : ")
      sql = "insert into user(name,age,contact) values(%s,%s,%s)"
      cursor.execute(sql,(name,age,contact))
      connection.commit()
      print("Operation is success...")
      

except mysql.connector.Error as e:
    if connection is None and connection.is_connected():
        connection.rollback()
        
finally:
    if connection is not None and connection.is_connected():
        connection.close()    