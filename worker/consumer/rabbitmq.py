import json
from abc import ABC, abstractmethod
from typing import Callable

import orjson
from aio_pika import Message, connect_robust
from aio_pika.abc import (AbstractRobustChannel, AbstractRobustConnection,
                          AbstractRobustQueue, ExchangeType, AbstractExchange, DeliveryMode)

from core.config import settings
from core.exceptions import QueueNotFound
from core.logger import logger


class Broker(ABC):
    """Абстрактный класс-интерфейс для брокера сообщений."""

    @abstractmethod
    async def connect(self, *args, **kwargs):
        """Устанавливает соединение."""
        raise NotImplementedError

    @abstractmethod
    async def send(self, *args, **kwargs) -> str:
        raise NotImplementedError

    @abstractmethod
    async def read(self, *args, **kwargs):
        raise NotImplementedError

    @abstractmethod
    async def close(self):
        raise NotImplementedError


class RabbitMQBroker(Broker):
    """Класс RabbitMQ брокера для обслуживания очередей сообщений"""

    def __init__(self, dsn: str | None = None):
        self._dsn = dsn or settings.rabbitmq_dsn
        self._connection: AbstractRobustConnection | None = None
        self._channel: AbstractRobustChannel | None = None
        self._exchange: AbstractExchange | None = None
        self.queues: dict[str, AbstractRobustQueue] = {}

    async def connect(self, exchange_name: str | None = settings.rabbitmq_exchange_name):
        try:
            logger.info(f'{self._dsn}')
            self._connection = await connect_robust(self._dsn)
            self._channel = await self._connection.channel()
            await self._declare_exchange(exchange_name)
            logger.info('RabbitMQ connection established')
            return self._connection
        except Exception as e:
            print(e)
            logger.error(f'Connection error: {e}')

    async def _declare_exchange(self, exchange_name: str):
        self._exchange = await self._channel.declare_exchange(exchange_name, ExchangeType.DIRECT)
        logger.debug('Exchange')

    async def declare_queue(self, queue_name: str):
        queue: AbstractRobustQueue = await self._channel.declare_queue(queue_name, durable=True)
        self.queues[queue_name] = queue
        logger.info(f'Queue: "{queue_name}" is declared')
        return queue

    async def bind(self, queue: AbstractRobustQueue, routing_key: str | None = None):
        routing_key = routing_key or queue.name
        await queue.bind(self._exchange, routing_key)
        logger.info(f'Binding: routing_key: {routing_key}, queue: "{queue.name}"')

    async def send(self, queue_name: str, message: dict, routing_key: str | None = None):
        if queue_name not in self.queues:
            logger.error(f'Queue "{queue_name}" not found')
            raise QueueNotFound(queue_name)
        routing_key = routing_key or queue_name
        encoded_message = orjson.dumps(message)
        message_model = Message(body=encoded_message, delivery_mode=DeliveryMode.PERSISTENT)
        await self._exchange.publish(
            message=message_model,
            routing_key=routing_key,
        )
        logger.info(f'Message ({message}) sent to "{queue_name}"')

    async def read(self, queue_name: str, callback_function: Callable):
        if queue_name not in self.queues:
            logger.error(f'Queue "{queue_name}" not found')
            raise QueueNotFound(queue_name)
        queue = await self._channel.get_queue(queue_name)
        await queue.consume(callback_function)
        logger.info(f'Consumer for queue "{queue_name}" started.')

    async def close(self):
        if self._connection:
            await self._connection.close()
        logger.info('Connection RabbitMQ is closed.')
