from mysql.connector import pooling
import os 

dbconfig = {
    "user": "root",
    "password": os.getenv("PASS_DB"), #He modificado esto, para poder usar Docker. "root" era la vieja password. 
    "host": os.getenv("HOST_DB"),     #"localhost" era el viejo dominio. 
    "port":3306,
    "database": "alumnoscursos"
}

connection_pool = pooling.MySQLConnectionPool(
    pool_name="alumnos_pool",
    pool_size=5,
    **dbconfig
)