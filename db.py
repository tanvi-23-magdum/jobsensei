import mysql.connector

def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Tanvimagdum@2005",
        database="jobsensei"
    )
    return connection