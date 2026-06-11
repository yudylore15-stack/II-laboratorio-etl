import re
from typing import Any, Dict

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

from app.database import cartas_collection
from app.services.analitica_utils import calcular_range_fecha, calcular_range_numerico, detectar_tipo_serie, distinct_count, null_count, value_counts

# Reutilizar la misma URL que etl_service.py
DATABASE_URL = "mysql+mysqlconnector://root:yasleidy08@localhost:3306/laboratorio_etl"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)


def _es_nombre_columna_valido(nombre: str) -> bool:
    return bool(re.fullmatch(r"[A-Za-z0-9_]+", nombre))


def obtener_analisis_columna(nombre: str):
    if not _es_nombre_columna_valido(nombre):
        raise ValueError(f"Columna '{nombre}' no es válida para análisis")

    session = SessionLocal()
    try:
        query = text(f"SELECT * FROM cartas_master WHERE {nombre} IS NOT NULL")
        result = session.execute(query)
        rows = result.mappings().all()
        df = pd.DataFrame(rows)
    finally:
        session.close()

    if df.empty or nombre not in df.columns:
        raise ValueError(f"Columna '{nombre}' no existe o no tiene datos")

    serie = df[nombre]
    tipo = detectar_tipo_serie(serie)
    output = {
        "columna": nombre,
        "tipo": tipo,
        "count": int(serie.count()),
        "distinct_count": distinct_count(serie),
        "null_count": null_count(serie),
        "value_counts": value_counts(serie)
    }

    if tipo == "numérica":
        output.update(calcular_range_numerico(pd.to_numeric(serie, errors="coerce")))
    elif tipo == "fecha":
        output.update(calcular_range_fecha(serie))
    else:
        output.update({"mean": None, "median": None, "std": None, "min": None, "max": None})

    return output


def obtener_perfil_por_id(id_valor: str) -> Dict[str, Any]:
    documento = cartas_collection.find_one({"_id": id_valor})
    vista_mongo = {} if documento is None else {k: v for k, v in documento.items() if k != "_id"}

    session = SessionLocal()
    try:
        query = text("SELECT * FROM cartas_master WHERE id_carta = :id")
        result = session.execute(query, {"id": id_valor}).mappings().all()
        vista_sql = dict(result[0]) if result else {}
    finally:
        session.close()

    if not vista_mongo and not vista_sql:
        raise ValueError(f"Perfil '{id_valor}' no encontrado")

    return {"vista_mongo": vista_mongo, "vista_sql": vista_sql}
