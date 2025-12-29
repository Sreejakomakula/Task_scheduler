import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Ksreeja134*",          
        database="task_db",
        auth_plugin="mysql_native_password"
    )
