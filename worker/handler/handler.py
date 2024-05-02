import json
from uuid import uuid4

import aio_pika
from sqlalchemy import text

from core.logger import logger
from database.notification_db import sessionLocal
from database.template_db import get_session
from handler import utils
from handler.enums import ActionType
from sender.sender import EmailSender


async def handler1(message: aio_pika.IncomingMessage) -> None:
    async with message.process():
        """
        Обрабатываем очередь 'manager': получаем данные, оформляем, отсылаем уведомления.
        """
        db = await anext(get_session())

        message_data = json.loads(message.body)

        template_id = message_data["template_id"]
        # Тип идентификатора пользователя (email, id)
        user_key_type = message_data["users"]["type"]
        if user_key_type == 'email':
            for user_key in message_data["users"]["emails"]:
                message_data = await \
                    utils.fill_general_template_data(db,
                                                     template_id,
                                                     user_key_type,
                                                     user_key)
                await _handler_process(message_data, 'manager')
        else:
            for user_key in message_data["users"]["ids"]:
                message_data = \
                    await utils.fill_general_template_data(db,
                                                           template_id,
                                                           user_key_type,
                                                           user_key)

                await _handler_process(message_data, 'manager')


async def handler2(message: aio_pika.IncomingMessage) -> None:
    async with message.process():
        """
        Обрабатываем очередь 'service': получаем данные, оформляем, отсылаем уведомления.
        """
        db = await anext(get_session())

        message_data = json.loads(message.body)

        message_data = await \
            utils.fill_registration_template_data(db, message_data)

        await _handler_process(message_data, 'service')


async def handler3(message: aio_pika.IncomingMessage) -> None:
    async with message.process():
        """Обрабатываем очередь 'scheduler': получаем данные, оформляем, отсылаем уведомления."""
        db = await anext(get_session())

        message_data = json.loads(message.body)

        if message_data["action_type"] == ActionType.WEEKLY_FILMS.value:
            for rec in message_data["users"]:
                message_data = \
                    await utils.fill_weekly_films_template_data(db,
                                                                ActionType.WEEKLY_FILMS.value,
                                                                rec)

                await _handler_process(message_data, 'scheduler')


async def _handler_process(message_data: dict,
                           queue_name: str) -> None:
    # Получаем данные из очереди
    logger.info(f'{queue_name}: {message_data=}')

    sender = EmailSender(
        user_email=message_data["email"],
        subject=message_data["subject"],
        content=message_data["template"],
    )
    await sender.send()

    # Получение сессии вынесено сюда для измебежания ошибки при закрытии
    # сессии
    async with sessionLocal() as db:
        notification_id = str(uuid4())
        info = json.dumps(message_data)
        user_id = message_data["user_id"]
        # Дата уведомления проставляется в базе автоматически
        await db.execute(text(f"INSERT INTO notifications (id, info, user_id) " \
                              f"VALUES ('{notification_id}', '{info}', '{user_id}')"))
        await db.commit()
