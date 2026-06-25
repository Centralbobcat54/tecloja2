from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, Field, field_validator

class ProdutoFormSchema(BaseModel):
    nome: str = Field(..., min_length=3, max_length=150)
    descricao: Optional[str] = Field(None, max_length=500)
    preco: Decimal = Field(..., gt=Decimal("0.00"))
    estoque: int = Field(..., ge=0)
    categoria_id: int = Field(..., ge=1)

    @field_validator("preco")
    def validar_preco_positivo(cls, v):
        if v <= 0:
            raise ValueError("O preço deve ser superior a zero.")
        return v


class ProdutoSchema(BaseModel):
    id: int
    nome: str
    descricao: Optional[str]
    preco: Decimal
    estoque: int
    categoria_id: int
    categoria_nome: str

    class Config:
        from_attributes = True
