# Laboratorio ETL - Analítica

Esta documentación describe los endpoints analíticos disponibles en la aplicación.

## Endpoints analíticos

- `GET /api/v1/analitica/columna/{nombre}`
  - Retorna estadísticas por columna de `cartas_master`.
  - Campos devueltos: `columna`, `tipo`, `count`, `distinct_count`, `null_count`, `mean`, `median`, `std`, `min`, `max`, `value_counts`.

- `GET /api/v1/perfil/{id}`
  - Retorna `vista_mongo` y `vista_sql` para un identificador de carta.

## Ejemplos de uso

### Obtener análisis de columna

`GET /api/v1/analitica/columna/hp`

Respuesta de ejemplo:

```json
{
  "columna": "hp",
  "tipo": "numérica",
  "count": 10,
  "distinct_count": 5,
  "null_count": 0,
  "mean": 35.2,
  "median": 33.0,
  "std": 8.6,
  "min": 10.0,
  "max": 50.0,
  "value_counts": {
    "35": 2,
    "30": 1,
    "40": 1
  }
}
```

### Obtener perfil por ID

`GET /api/v1/perfil/xy7-10`

Respuesta de ejemplo:

```json
{
  "vista_mongo": {
    "nombre": "Pikachu",
    "tipo": "Eléctrico"
  },
  "vista_sql": {
    "id_carta": "xy7-10",
    "nombre": "Pikachu",
    "hp": 60
  }
}
```

## Ejecución de tests

```bash
pytest -q
```
