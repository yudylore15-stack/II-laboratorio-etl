from typing import Any, Dict, Optional

from pydantic import BaseModel


class AnaliticaColumnaResponse(BaseModel):
    columna: str
    tipo: str
    count: int
    distinct_count: int
    null_count: int
    mean: Optional[float] = None
    median: Optional[float] = None
    std: Optional[float] = None
    min: Optional[Any] = None
    max: Optional[Any] = None
    value_counts: Dict[str, int]

    class Config:
        schema_extra = {
            "example": {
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
        }


class PerfilResponse(BaseModel):
    vista_mongo: Dict[str, Any]
    vista_sql: Dict[str, Any]

    class Config:
        schema_extra = {
            "example": {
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
        }
