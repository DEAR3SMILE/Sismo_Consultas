CREATE TABLE sismos (
    id_sismo VARCHAR PRIMARY KEY,
    fecha TIMESTAMPTZ,
    magnitud NUMERIC,
    lugar VARCHAR,
    longitud NUMERIC,
    latitud NUMERIC,
    profundidad NUMERIC
);