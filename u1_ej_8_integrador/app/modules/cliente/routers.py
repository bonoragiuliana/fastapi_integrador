from typing import List, Optional

from fastapi import APIRouter, HTTPException, Path, Query, status

from . import services
from .schemas import ClienteCreate, ClienteRead


router = APIRouter(
    prefix="/clientes",
    tags=["Clientes"]
)


@router.post("/", response_model=ClienteRead, status_code=status.HTTP_201_CREATED)
def crear_cliente(data: ClienteCreate):
    return services.crear(data)


@router.get("/", response_model=List[ClienteRead], status_code=status.HTTP_200_OK)
def listar_clientes(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, le=50),
    nombre: Optional[str] = Query(default=None, min_length=1),
    activo: Optional[bool] = Query(default=None)
):
    return services.listar(skip=skip, limit=limit, nombre=nombre, activo=activo)


@router.get("/{id}", response_model=ClienteRead, status_code=status.HTTP_200_OK)
def obtener_cliente(id: int = Path(..., gt=0)):
    cliente = services.obtener_por_id(id)

    if cliente is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente no encontrado"
        )

    return cliente


@router.put("/{id}", response_model=ClienteRead, status_code=status.HTTP_200_OK)
def actualizar_cliente(data: ClienteCreate, id: int = Path(..., gt=0)):
    cliente_actualizado = services.actualizar(id, data)

    if cliente_actualizado is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente no encontrado"
        )

    return cliente_actualizado


@router.put("/{id}/desactivar", response_model=ClienteRead, status_code=status.HTTP_200_OK)
def desactivar_cliente(id: int = Path(..., gt=0)):
    cliente = services.desactivar(id)

    if cliente is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente no encontrado"
        )

    return cliente