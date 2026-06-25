from typing import List
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.produto import Categoria, Produto
from app.schemas.produto_schema import ProdutoFormSchema, ProdutoSchema
from app.schemas.mappers import Mapper
from app.exceptions import ResourceNotFoundException

class ProdutoService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def listar_todos(self) -> List[ProdutoSchema]:
        query = select(Produto)
        result = await self.session.execute(query)
        produtos = result.scalars().all()
        return [Mapper.produto_to_schema(p) for p in produtos]

    async def buscar_por_id(self, id: int) -> ProdutoSchema:
        p = await self.session.get(Produto, id)
        if not p:
            raise ResourceNotFoundException(f"Produto não encontrado com ID {id}")
        return Mapper.produto_to_schema(p)

    async def pesquisar_por_nome(self, busca: str) -> List[ProdutoSchema]:
        query = select(Produto).where(Produto.nome.ilike(f"%{busca}%"))
        result = await self.session.execute(query)
        produtos = result.scalars().all()
        return [Mapper.produto_to_schema(p) for p in produtos]

    async def criar(self, form: ProdutoFormSchema) -> ProdutoSchema:
        cat = await self.session.get(Categoria, form.categoria_id)
        if not cat:
            raise ResourceNotFoundException(f"Categoria {form.categoria_id} não encontrada.")

        p = Produto(
            nome=form.nome,
            descricao=form.descricao,
            preco=form.preco,
            estoque=form.estoque,
            categoria=cat
        )
        self.session.add(p)
        await self.session.flush()  # Gera o ID do banco antes do commit
        return Mapper.produto_to_schema(p)

    async def atualizar(self, id: int, form: ProdutoFormSchema) -> ProdutoSchema:
        p = await self.session.get(Produto, id)
        if not p:
            raise ResourceNotFoundException(f"Produto {id} não encontrado.")

        cat = await self.session.get(Categoria, form.categoria_id)
        if not cat:
            raise ResourceNotFoundException(f"Categoria {form.categoria_id} não encontrada.")

        p.nome = form.nome
        p.descricao = form.descricao
        p.preco = form.preco
        p.estoque = form.estoque
        p.categoria = cat

        await self.session.flush()
        return Mapper.produto_to_schema(p)

    async def deletar(self, id: int) -> None:
        p = await self.session.get(Produto, id)
        if not p:
            raise ResourceNotFoundException(f"Produto {id} não encontrado.")
        await self.session.delete(p)
        await self.session.flush()
