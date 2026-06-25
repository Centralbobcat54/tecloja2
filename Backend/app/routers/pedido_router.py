from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.schemas.pedido_schema import PedidoFormSchema, PedidoSchema
from app.services.pedido_service import PedidoService
from app.security import obter_usuario_logado

router = APIRouter(prefix="/api/pedidos", tags=["Pedidos"])

@router.post("", response_model=PedidoSchema, status_code=status.HTTP_201_CREATED)
async def checkout(
    form: PedidoFormSchema,
    db: AsyncSession = Depends(get_db),
    _ = Depends(obter_usuario_logado)
):
    service = PedidoService(db)
    return await service.realizar_pedido(form)
