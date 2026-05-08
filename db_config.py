import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='',  # Your MySQL password here
        database='student_tracker'
    )
