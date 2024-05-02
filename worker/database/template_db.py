# database/template_db.py
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base, sessionmaker

from core.config import settings


Base = declarative_base()

dsn = (f'postgresql+asyncpg://{settings.admin_p_postgres_user}:{settings.admin_p_postgres_password}'
       f'@{settings.admin_p_postgres_host}:{settings.admin_p_postgres_port}/{settings.admin_p_postgres_db}')
engine = create_async_engine(dsn, echo=settings.admin_p_postgres_db_echo, future=True)
sessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


async def get_session() -> AsyncSession:
    async with sessionLocal() as session:
        yield session
