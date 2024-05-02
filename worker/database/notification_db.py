# database/notification_db.py
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base, sessionmaker

from core.config import settings


Base = declarative_base()

dsn = (f'postgresql+asyncpg://'
       f'{settings.notify_postgres_user}:'
       f'{settings.notify_postgres_password}'
       f'@{settings.notify_postgres_host}:'
       f'{settings.notify_postgres_port}/{settings.notify_postgres_db}')

engine = create_async_engine(dsn, echo=settings.notify_postgres_db_echo,
                             future=True)
sessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


# async def get_notify_session() -> AsyncSession:
#     async with sessionLocal() as session:
#         yield session
