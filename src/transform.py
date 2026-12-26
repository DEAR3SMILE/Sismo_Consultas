import json
from extract import peticion_y_respuesta
from datetime import datetime,timezone

def json_a_tablas(ruta):

    with open(ruta, "r", encoding="utf-8") as f:
        datos = json.load(f)

    lista_sismos = []

    for sismo in datos["features"]:
        ms = sismo["properties"]["time"]
        fecha_utc = datetime.fromtimestamp(ms / 1000.0,tz=timezone.utc)


        fila_sismo = {
            "id_sismo": sismo["id"],
            "fecha": fecha_utc.isoformat(),
            "magnitud": sismo["properties"]["mag"],
            "lugar":sismo["properties"]["place"],
            "longitud": sismo["geometry"]["coordinates"][0],
            "latitud": sismo["geometry"]["coordinates"][1],
            "profundidad": sismo["geometry"]["coordinates"][2]
        }

        lista_sismos.append(fila_sismo)
    print(len(lista_sismos))
    return lista_sismos

if __name__ == "__main__":
    json_a_tablas(peticion_y_respuesta())