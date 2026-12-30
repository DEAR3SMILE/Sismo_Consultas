# Sismo_Consultas

## Qué hace

Sismo_Consultas es un pipeline diseñado para extraer datos de USGS
mediante su API. Obtiene los sismos de un territorio definido por
latitudes y longitudes mínimas y máximas, desde una fecha inicial hasta
el día de la consulta. Estos valores y la magnitud mínima se cambian en
src/config.py.

El resultado se guarda en un archivo JSON en la carpeta data/raw. Luego,
transform.py lo lee y convierte cada sismo en una fila con su
identificador, fecha, magnitud, lugar, longitud, latitud y profundidad.

Por último, load.py inserta las filas en la tabla sismos de PostgreSQL,
creada con sql/schema.sql. Usa ON CONFLICT sobre el identificador, así
que no hay duplicados sin importar cuántas veces se consulte.

## Requerimientos

Para ejecutarlo con Docker (recomendado):
- Git
- Docker Desktop, abierto

Para ejecutar el código sin Docker, además:
- Python 3.11
- Las librerías de `requirements.txt`

La base de datos corre en Docker en los dos casos.

## Cómo ejecutarlo

1. Clonar y entrar a la carpeta:
   ```
   git clone https://github.com/DEAR3SMILE/Sismo_Consultas
   cd Sismo_Consultas
   ```
2. Copiar `.env.example` como `.env` y llenar los valores.
3. Encender la base:
   ```
   docker compose up -d --wait postgres
   ```
4. Crear la tabla, solo la primera vez (PowerShell):
   ```
   Get-Content sql/schema.sql | docker compose exec -T postgres psql -U <usuario> -d <base>
   ```
5. Ejecutar el pipeline y ver el resultado:
   ```
   docker compose up --build -d
   docker compose logs pipeline
   ```

### Sin Docker para el código

Después del paso 4:
```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python src/main.py
```
## Limitaciones

- USGS no registra todos los sismos pequeños ocurridos en Colombia, así
  que los datos no son un catálogo completo.
- La tabla no tiene el departamento de cada sismo. Solo guarda el texto
  del campo lugar, las coordenadas y la profundidad.
- La zona consultada es un rectángulo, por lo que puede incluir sismos
  de países vecinos o del mar.

## Pruebas realizadas

Consultas ejecutadas en diciembre de 2026:

| Fecha inicial | Sismos obtenidos |
|---|---|
| 2026-12-01 | 12 |
| 2025-01-01 | 583 |

Al ejecutar el pipeline varias veces no se duplicaron registros.

## Autor

Jorge Humberto Leyes Rojas ([DEAR3SMILE](https://github.com/DEAR3SMILE)),
estudiante de Tecnología en Desarrollo de Software, Universidad del Valle.