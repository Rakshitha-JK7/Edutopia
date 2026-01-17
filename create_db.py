import pymysql

connection = pymysql.connect(
    host='localhost',
    user='root',
    password='1q2w3e..;JK'
)

try:
    with connection.cursor() as cursor:
        cursor.execute("CREATE DATABASE study")
        print("Database 'study' created successfully")
except Exception as e:
    print(f"Error: {e}")
finally:
    connection.close()
