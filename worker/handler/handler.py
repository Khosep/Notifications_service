import json

import aio_pika

from core.logger import logger
from sender.sender import EmailSender


async def handler1(message: aio_pika.IncomingMessage) -> None:
    async with message.process():
        """
        Обрабатываем очередь 'manager': получаем данные, оформляем, отсылаем уведомления.
        """
        await _handler_process(message, 'manager')


async def handler2(message: aio_pika.IncomingMessage) -> None:
    async with message.process():
        """
        Обрабатываем очередь 'service': получаем данные, оформляем, отсылаем уведомления.
        """
        await _handler_process(message, 'service')


async def handler3(message: aio_pika.IncomingMessage) -> None:
    async with message.process():
        """Обрабатываем очередь 'scheduler': получаем данные, оформляем, отсылаем уведомления."""

        await _handler_process(message, 'scheduler')


async def _handler_process(message: aio_pika.IncomingMessage,
                           queue_name: str) -> None:
    # Получаем данные из очереди
    message_data = json.loads(message.body)
    logger.info(f'{queue_name}: {message_data=}')

    sender = EmailSender(
        user_email=message_data["email"],
        subject=message_data["subject"],
        content=message_data["template"],
    )
    await sender.send()
