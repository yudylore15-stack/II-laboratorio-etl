from fastapi import APIRouter, HTTPException
from app.services.analitica_service import (
    obtener_analisis_columna,
    obtener_perfil_por_id,
)

router = APIRouter(
    prefix="/api/v1",
    tags=["Analítica"]
)

@router.get("/analitica/columna/{nombre}")
def analisis_columna(nombre: str):
    try:
        return obtener_analisis_columna(nombre)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception:
        raise HTTPException(status_code=500, detail="Error interno en analítica")

@router.get("/perfil/{id_personaje}")
def perfil(id_personaje: str):
    try:
        return obtener_perfil_por_id(id_personaje)
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=500, detail="Error interno en analítica")
