from fastapi import APIRouter, HTTPException
import logging
from app.services.analitica_service import (
    obtener_analisis_columna,
    obtener_perfil_por_id,
)
from app.views.analitica_schemas import AnaliticaColumnResponse, PerfilResponse

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api/v1",
    tags=["Analítica"]
)

def analisis_columna(nombre: str):
@router.get("/analitica/columna/{nombre}", response_model=AnaliticaColumnResponse)
def analisis_columna(nombre: str):
    try:
        resultado = obtener_analisis_columna(nombre)
        logger.info("Analisis columna %s ejecutado", nombre)
        # Encapsular resultado en el schema genérico
        return {
            "columna": resultado.get("columna"),
            "tipo": resultado.get("tipo"),
            "nulos": resultado.get("nulos", 0),
            "extra": {k: v for k, v in resultado.items() if k not in ("columna", "tipo", "nulos")}
        }
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception:
        logger.exception("Error interno en analitica columna %s", nombre)
        raise HTTPException(status_code=500, detail="Error interno en analítica")

def perfil(id_personaje: str):
@router.get("/perfil/{id_personaje}", response_model=PerfilResponse)
def perfil(id_personaje: str):
    try:
        resultado = obtener_perfil_por_id(id_personaje)
        logger.info("Perfil consultado %s", id_personaje)
        return PerfilResponse(**{
            "id": resultado.get("id"),
            "vista_mongo": resultado.get("vista_mongo"),
            "vista_sql": resultado.get("vista_sql"),
            "warning": resultado.get("warning")
        })
    except HTTPException:
        raise
    except Exception:
        logger.exception("Error interno en perfil %s", id_personaje)
        raise HTTPException(status_code=500, detail="Error interno en analítica")
