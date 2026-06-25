from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from app.config import settings

engine = create_async_engine(settings.DATABASE_URL, echo=True)
async_session = async_sessionmaker(engine, expire_on_commit=False)

# Injetado nos routers para expor a transação limpa
async def get_db() -> AsyncSession:
    async with async_session() as session:
        yield session
