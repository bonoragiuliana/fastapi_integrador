from pydantic import BaseModel, Field


class ClienteBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=100)
    email: str = Field(..., min_length=5, max_length=100, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    edad: int = Field(..., ge=18, le=120)
    activo: bool = True


class ClienteCreate(ClienteBase):
    pass


class ClienteRead(ClienteBase):
    id: int
