from pydantic import BaseModel
from typing import Optional

class Libro(BaseModel):
    titulo: str
    autor: str
    anio: int
    genero: Optional[str] = None