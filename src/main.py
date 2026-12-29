from extract import peticion_y_respuesta
from transform import json_a_tablas
from load import carga_DB

if __name__ == "__main__":
    ruta = peticion_y_respuesta()
    lista_sismos = json_a_tablas(ruta)
    carga_DB(lista_sismos)

