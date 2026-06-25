import asyncio
from decimal import Decimal
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from passlib.context import CryptContext

from app.config import settings
from app.models.produto import Categoria, Produto
from app.models.pedido import Cliente
from app.models.usuario import Usuario

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

async def seed_data():
    engine = create_async_engine(settings.DATABASE_URL, echo=True)
    async_session = async_sessionmaker(engine, expire_on_commit=False)

    print("🌱 Iniciando o Seeding de dados da TecLoja 02...")

    async with async_session() as session:
        async with session.begin():
            smartphones = Categoria(nome="Smartphones")
            notebooks = Categoria(nome="Notebooks")
            acessorios = Categoria(nome="Acessórios")

            session.add_all([smartphones, notebooks, acessorios])

            produtos = [
                Produto(nome="iPhone 15 Pro Max", descricao="Tela Super Retina XDR, chip A17 Pro e câmera de 48MP.", preco=Decimal("9499.00"), estoque=10, categoria=smartphones),
                Produto(nome="Galaxy S24 Ultra", descricao="Snapdragon 8 Gen 3 e Galaxy AI.", preco=Decimal("8499.00"), estoque=8, categoria=smartphones),
                Produto(nome="MacBook Pro 16 M3 Max", descricao="Chip M3 Max premium.", preco=Decimal("34999.00"), estoque=3, categoria=notebooks),
                Produto(nome="Notebook Dell XPS 13", descricao="Intel Core Ultra 7, 16GB RAM.", preco=Decimal("11999.00"), estoque=5, categoria=notebooks),
                Produto(nome="Headphone Sony WH-1000XM5", descricao="Cancelamento de ruído premium.", preco=Decimal("2199.00"), estoque=15, categoria=acessorios)
            ]

            session.add_all(produtos)

            session.add_all([
                Cliente(nome="Maria Silva", email="maria@gmail.com"),
                Cliente(nome="José Souza", email="jose@gmail.com"),
                Usuario(username="admin@tecloja.com", password_hash=pwd_context.hash("admin123"), papel="ROLE_ADMIN"),
                Usuario(username="cliente@tecloja.com", password_hash=pwd_context.hash("cliente123"), papel="ROLE_USER")
            ])

        await session.commit()

    await engine.dispose()
    print("✨ Seeding concluído com sucesso!")

if __name__ == "__main__":
    asyncio.run(seed_data())
