from typing import List, Optional
from fastapi import HTTPException, status

from .schemas import ClienteCreate, ClienteRead


db_clientes: List[ClienteRead] = []
id_counter = 1


def crear(data: ClienteCreate) -> ClienteRead:
    global id_counter

    for cliente in db_clientes:
        if cliente.email.lower() == data.email.lower():
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="Ya existe un cliente con ese email"
            )

    nuevo = ClienteRead(
        id=id_counter,
        **data.model_dump()
    )

    db_clientes.append(nuevo)
    id_counter += 1
    return nuevo


def listar(skip: int = 0, limit: int = 10, nombre: Optional[str] = None, activo: Optional[bool] = None) -> List[ClienteRead]:
    clientes_filtrados = db_clientes

    if nombre is not None:
        clientes_filtrados = [
            c for c in clientes_filtrados
            if nombre.lower() in c.nombre.lower()
        ]

    if activo is not None:
        clientes_filtrados = [
            c for c in clientes_filtrados
            if c.activo == activo
        ]

    return clientes_filtrados[skip: skip + limit]


def obtener_por_id(cliente_id: int) -> Optional[ClienteRead]:
    for cliente in db_clientes:
        if cliente.id == cliente_id:
            return cliente
    return None


def actualizar(cliente_id: int, data: ClienteCreate) -> Optional[ClienteRead]:
    for i, cliente in enumerate(db_clientes):
        if cliente.id == cliente_id:
            for otro in db_clientes:
                if otro.id != cliente_id and otro.email.lower() == data.email.lower():
                    raise HTTPException(
                        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                        detail="Ya existe un cliente con ese email"
                    )

            actualizado = ClienteRead(
                id=cliente_id,
                **data.model_dump()
            )
            db_clientes[i] = actualizado
            return actualizado

    return None


def desactivar(cliente_id: int) -> Optional[ClienteRead]:
    for i, cliente in enumerate(db_clientes):
        if cliente.id == cliente_id:
            cliente_actualizado = ClienteRead(
                id=cliente.id,
                nombre=cliente.nombre,
                email=cliente.email,
                edad=cliente.edad,
                activo=False
            )
            db_clientes[i] = cliente_actualizado
            return cliente_actualizado

    return None