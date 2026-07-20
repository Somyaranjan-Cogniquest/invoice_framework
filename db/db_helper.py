import mysql.connector


def get_connection(db_config):

    connection = mysql.connector.connect(

        host=db_config["host"],

        user=db_config["user"],

        passwd=db_config["password"],

        database=db_config["database"],

        port=db_config["port"]
    )

    cursor = connection.cursor()

    return connection, cursor