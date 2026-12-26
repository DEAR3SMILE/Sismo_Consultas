# Sismo_Consultas

## Qué hace

Sismo_Consultas es un pipeline diseñado para extraer datos de USGS mediante su API. Obtiene los sismos de un territorio, definido en la URL por latitudes y longitudes mínimas y máximas, desde una fecha inicial hasta el día de la consulta. El resultado se guarda en un archivo JSON en la carpeta data/raw.Luego de guardar el JSON, transform.py lo lee y convierte cada sismo en una fila con su identificador, fecha, magnitud, lugar, longitud, latitud y profundidad.

## Requerimientos

- Python 3.11
- Las librerías de `requirements.txt`

## Cómo ejecutarlo

1. Clonar el repositorio: `git clone https://github.com/DEAR3SMILE/Sismo_Consultas`
2. Abrir una terminal en la carpeta `Sismo_Consultas`
3. Crear el entorno virtual: `python -m venv .venv`
4. Activar el entorno virtual: `.venv\Scripts\Activate.ps1`
5. Instalar las librerías: `pip install -r requirements.txt`
6. Ejecutar: `python src/transform.py`
