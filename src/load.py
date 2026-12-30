import os
import psycopg2
from transform import json_a_tablas
from dotenv import load_dotenv

from extract import peticion_y_respuesta

def carga_DB(lista_sismos):

    load_dotenv()

    conn = psycopg2.connect(
        user=os.getenv("POSTGRES_USER"),
        database=os.getenv("POSTGRES_DB"),
        password=os.getenv("POSTGRES_PASSWORD"),
        host=os.getenv("POSTGRES_HOST","localhost"),
        port="5432"
    )

    cursor = conn.cursor()

    for fila in lista_sismos:
        
        cursor.execute("""INSERT INTO sismos (id_sismo,fecha,magnitud,lugar,longitud,latitud,profundidad) VALUES (%s,%s,%s,%s,%s,%s,%s) on conflict (id_sismo) do nothing""",(fila["id_sismo"],fila["fecha"],fila["magnitud"],fila["lugar"],fila["longitud"],fila["latitud"],fila["profundidad"]))

    conn.commit()
    cursor.close()
    conn.close()

if __name__ == "__main__":
    carga_DB(json_a_tablas(peticion_y_respuesta()))