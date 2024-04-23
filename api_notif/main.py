import asyncio
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from fastapi.responses import ORJSONResponse

from api.v1 import notification
from core.config import settings
from core.logger import logger
from db import rabbitmq_producer
from rabbitmq import RabbitMQBroker


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Определение логики работы (запуска и остановки) приложения."""

    # Логика при запуске приложения.
    rabbitmq_producer.producer = RabbitMQBroker(dsn=settings.rabbitmq_dsn)
    await rabbitmq_producer.producer.connect(exchange_name=settings.rabbitmq_exchange_name)
    for queue_name in settings.rabbitmq_queues:
        queue = await rabbitmq_producer.producer.declare_queue(queue_name)
        # TODO routing_key не передан, т.е. совпадает с названием очереди:
        await rabbitmq_producer.producer.bind(queue)
    #await asyncio.Future()
    logger.info("Приложение запущено")
    yield
    # Логика при завершении приложения.
    await rabbitmq_producer.producer.close()
    logger.info("Приложение остановлено")


app = FastAPI(
    lifespan=lifespan,
    title=settings.project_name,
    description=settings.description,
    version=settings.version,
    docs_url=settings.openapi_docs_url,
    openapi_url=settings.openapi_url,
)

app.include_router(
    notification.router, prefix=settings.prefix, tags=["Notification"]
)

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.notif_fastapi_host,
        port=settings.notif_fastapi_port,
    )
