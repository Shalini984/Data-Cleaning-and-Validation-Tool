
import os
import mysql.connector


def connect_db():

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="data_cleaning_tool"
    )

    return connection
