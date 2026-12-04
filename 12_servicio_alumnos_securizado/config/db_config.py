from mysql.connector import pooling
import os
""" dbconfig = {
    "user": "root",
    "password": os.getenv("PASS_DB"),
    "host": os.getenv("HOST_DB"),
    "port":3306,
    "database": "alumnoscursos"
} """
dbconfig = {
    "user": "root",
    "password": "root",
    "host": "localhost",
    "port":3306,
    "database": "alumnoscursos"
}

connection_pool = pooling.MySQLConnectionPool(
    pool_name="alumnos_pool",
    pool_size=5,
    **dbconfig
)