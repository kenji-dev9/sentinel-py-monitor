from pydantic import BaseModel, Field, validator
from typing import Literal


class EventoSeguridad(BaseModel):
    id_evento: str = Field(..., min_length=10)
    servicio: Literal["S3", "EC2", "IAM", "RDS"]
    severidad: Literal["INFO", "WARNING", "CRITICAL"]
    ip_origen: str

    @validator('ip_origen')
    def validar_ip_interna(cls, v):
        if not v.startswith("192.168."):
            raise ValueError(f"🚫 IP EXTERNA DETECTADA: {v}")
        return v
