from datetime import datetime
from decimal import Decimal
from typing import List
from pydantic import BaseModel, Field

class ItemPedidoFormSchema(BaseModel):
    produto_id: int = Field(..., ge=1)
    quantidade: int = Field(..., ge=1)


class PedidoFormSchema(BaseModel):
    cliente_id: int = Field(..., ge=1)
    itens: List[ItemPedidoFormSchema] = Field(..., min_length=1)


class ItemPedidoSchema(BaseModel):
    id: int
    produto_id: int
    produto_nome: str
    quantidade: int
    preco_unitario: Decimal
    subtotal: Decimal

    class Config:
        from_attributes = True


class PedidoSchema(BaseModel):
    id: int
    data_pedido: datetime
    status: str
    cliente_id: int
    cliente_nome: str
    itens: List[ItemPedidoSchema]
    valor_total: Decimal

    class Config:
        from_attributes = True
