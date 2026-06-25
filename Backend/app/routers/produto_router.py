from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.schemas.produto_schema import ProdutoFormSchema, ProdutoSchema
from app.services.produto_service import ProdutoService
from app.security import RoleRequired

router = APIRouter(prefix="/api/produtos", tags=["Produtos"])

# Rota pública: Catálogo da loja
@router.get("", response_model=List[ProdutoSchema])
async def listar(db: AsyncSession = Depends(get_db)):
    service = ProdutoService(db)
    return await service.listar_todos()

# Rota pública: Detalhe do eletrônico
@router.get("/{id}", response_model=ProdutoSchema)
async def obter_por_id(id: int, db: AsyncSession = Depends(get_db)):
    service = ProdutoService(db)
    return await service.buscar_por_id(id)

# Rota pública: Pesquisa dinâmica
@router.get("/pesquisa/", response_model=List[ProdutoSchema])
async def pesquisar(nome: str, db: AsyncSession = Depends(get_db)):
    service = ProdutoService(db)
    return await service.pesquisar_por_nome(nome)

# Protegida: Somente administradores cadastram
@router.post("", response_model=ProdutoSchema, status_code=status.HTTP_201_CREATED)
async def criar(
    form: ProdutoFormSchema,
    db: AsyncSession = Depends(get_db),
    _ = Depends(RoleRequired(["ROLE_ADMIN"]))
):
    service = ProdutoService(db)
    return await service.criar(form)

# Protegida: Somente administradores editam
@router.put("/{id}", response_model=ProdutoSchema)
async def atualizar(
    id: int,
    form: ProdutoFormSchema,
    db: AsyncSession = Depends(get_db),
    _ = Depends(RoleRequired(["ROLE_ADMIN"]))
):
    service = ProdutoService(db)
    return await service.atualizar(id, form)

# Protegida: Somente administradores apagam
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def deletar(
    id: int,
    db: AsyncSession = Depends(get_db),
    _ = Depends(RoleRequired(["ROLE_ADMIN"]))
):
    service = ProdutoService(db)
    await service.deletar(id)
