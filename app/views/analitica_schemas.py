from typing import Any, Dict, Optional
from pydantic import BaseModel


class PerfilResponse(BaseModel):
    id: str
    vista_mongo: Optional[Dict[str, Any]]
    vista_sql: Optional[Dict[str, Any]]
    warning: Optional[str] = None


class AnaliticaColumnResponse(BaseModel):
    columna: str
    tipo: str
    nulos: int
    # otros campos dependen del tipo; permitimos cualquier dato adicional
    extra: Optional[Dict[str, Any]] = None
