import pandas as pd
from fastapi import HTTPException
from sqlalchemy import inspect, text
from app.database import cartas_collection
from app.database import client as mongo_client
from app.models.personajes_sql import Base
from app.services.etl_service import engine
from app.database import db
from app.services.utils import detectar_tipo_serie, value_counts_serie
import logging


logger = logging.getLogger(__name__)


def _cargar_df_sql():
    with engine.begin() as connection:
        result = connection.execute(text("SELECT * FROM cartas_master"))
        columnas = result.keys()
        filas = result.fetchall()
    if not filas:
        return pd.DataFrame(columns=columnas)
    return pd.DataFrame(filas, columns=columnas)


def _detectar_tipo(columna, serie: pd.Series):
    return detectar_tipo_serie(serie)


def _value_counts(serie: pd.Series):
    return value_counts_serie(serie)


def obtener_analisis_columna(nombre: str):
    # Validar input
    if not isinstance(nombre, str) or not nombre.strip():
        raise ValueError("Nombre de columna inválido")

    df = _cargar_df_sql()
    if nombre not in df.columns:
        raise ValueError(f"Columna no encontrada: {nombre}")

    serie = df[nombre]
    tipo = _detectar_tipo(nombre, serie)
    nulos = int(serie.isna().sum())

    if tipo == "numerica":
        return {
            "columna": nombre,
            "tipo": tipo,
            "min": None if serie.dropna().empty else float(serie.min()),
            "max": None if serie.dropna().empty else float(serie.max()),
            "promedio": None if serie.dropna().empty else float(serie.mean()),
            "mediana": None if serie.dropna().empty else float(serie.median()),
            "desviacion_std": None if serie.dropna().empty else float(serie.std()),
            "nulos": nulos,
            "value_counts": _value_counts(serie)
        }

    if tipo == "fecha":
        fechas = pd.to_datetime(serie, errors="coerce")
        fechas = fechas.dt.date.dropna()
        return {
            "columna": nombre,
            "tipo": tipo,
            "min": None if fechas.empty else str(fechas.min()),
            "max": None if fechas.empty else str(fechas.max()),
            "rango_dias": None if fechas.empty else int((fechas.max() - fechas.min()).days),
            "nulos": nulos,
            "value_counts": _value_counts(serie)
        }

    if tipo == "booleana":
        true_count = int(serie.fillna(False).sum())
        false_count = int((~serie.fillna(False)).sum())
        return {
            "columna": nombre,
            "tipo": tipo,
            "true": true_count,
            "false": false_count,
            "nulos": nulos,
            "value_counts": _value_counts(serie)
        }

    # Categorica
    return {
        "columna": nombre,
        "tipo": tipo,
        "valores_unicos": int(serie.nunique(dropna=True)),
        "distribucion": _value_counts(serie),
        "valor_mas_comun": None if serie.dropna().empty else str(serie.mode().iat[0]),
        "nulos": nulos
    }


def obtener_perfil_por_id(id_personaje: str):
    vista_mongo = cartas_collection.find_one({"_id": id_personaje})

    with engine.begin() as connection:
        result = connection.execute(
            text("SELECT * FROM cartas_master WHERE id_carta = :id_carta"),
            {"id_carta": id_personaje}
        )
        fila = result.fetchone()

    vista_sql = None
    if fila:
        try:
            vista_sql = dict(fila._mapping)
        except Exception:
            try:
                vista_sql = dict(fila)
            except Exception:
                vista_sql = None

    if not vista_mongo and not vista_sql:
        raise HTTPException(status_code=404, detail="Registro no encontrado en Mongo ni en MySQL.")

    respuesta = {
        "id": id_personaje,
        "vista_mongo": vista_mongo,
        "vista_sql": vista_sql,
    }
    if vista_mongo and not vista_sql:
        respuesta["warning"] = "Registro existe en Mongo pero no en MySQL. Posiblemente no se ha ejecutado /transformar o el registro falló en la transformación."
    elif vista_sql and not vista_mongo:
        respuesta["warning"] = "Registro existe en MySQL pero no en Mongo. Posiblemente se eliminó el documento crudo en Mongo."

    return respuesta
