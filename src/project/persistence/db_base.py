import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from sqlalchemy.ext.asyncio import (
    async_sessionmaker,
    AsyncSession,
    create_async_engine,
)
from sqlalchemy.orm import declarative_base
from sqlalchemy.sql import text


Base = declarative_base()


class PostgresDB:
    def __init__(self, db_url: str, echo: bool = False):
        self.url = db_url
        # TODO consider adding host, port, and name for logging purposes

        self._engine = create_async_engine(
            url=db_url,
            pool_size=5,
            pool_use_lifo=False,
            pool_timeout=5,
            echo=echo,
            # json_serializer=serializer,
            future=True
        )

        #self._make_session = async_sessionmaker[AsyncSession](
        self._make_session = async_sessionmaker(
            bind=self._engine,
            class_=AsyncSession,
            expire_on_commit=True,
            autoflush=True,
            autocommit=False,
        )

    async def test_connection(self) -> bool:
        async with self._make_session() as session:
            await session.execute(text("SELECT 1"))
        logging.debug("Connection to DB OK")
        return True


    async def start_transaction(self) -> AsyncIterator[AsyncSession]:
        async with self._make_session as session:
            async with session.begin():
                yield session
