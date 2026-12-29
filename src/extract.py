import json
import requests as rq
from pathlib import Path
from datetime import datetime

from config import fecha_url,minlatitude,minlongitude,minmagnitude,maxlatitude,maxlongitude

def peticion_y_respuesta():
    
    url = f"https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime={fecha_url}&minmagnitude={minmagnitude}&minlatitude={minlatitude}&maxlatitude={maxlatitude}&minlongitude={minlongitude}&maxlongitude={maxlongitude}&eventtype=earthquake"

    try:
        respuesta = rq.get(url=url,timeout=5)
        respuesta.raise_for_status()
        datos = respuesta.json()
    except rq.exceptions.RequestException as e:
        print(f"La peticion ha fallado debido a: {e}")
        raise

    print("-" * 30)
    fecha = datetime.now().strftime("%Y-%m-%d")

    nombre_raw = f"Sismos_del_({fecha_url})_consultados_en_{fecha}_raw.json"

    raiz = Path(__file__).parent.parent

    carpeta_raw = raiz / "data" / "raw"

    ruta = carpeta_raw / nombre_raw

    carpeta_raw.mkdir(parents=True,exist_ok=True) 

    with open(ruta, "w",encoding="utf-8") as f:
        json.dump(datos,f,indent=2, ensure_ascii=False)

    print(f"El archivo ha sido almacenado exitosamente y contiene {len(datos['features'])} sismos")

    return ruta

if __name__ == "__main__":
    peticion_y_respuesta()