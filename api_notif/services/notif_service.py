from functools import lru_cache
from typing import Any
from enums import ActionType, UserKeyType

from sqlalchemy.ext.asyncio import AsyncSession

from core.config import settings
from rabbitmq import RabbitMQBroker
from services import utils


class NotifService:
    """Класс для обработки поступающих данных и передачи в очередь сообщений."""

    async def send_notification_to_broker(
            self,
            producer: RabbitMQBroker,
            message_data: Any,
            db: AsyncSession,
            action_type: str
    ):
        if action_type == ActionType.REGISTRATION.value:
            queue_name = settings.rabbitmq_queue_service
            queue_data = await \
                utils.fill_registration_template_data(
                    db, message_data)

            await producer.send(queue_name, queue_data)

        # Общее письмо от менеджера
        elif action_type == ActionType.MANAGER.value:
            template_id = message_data.template_id
            # Тип идентификатора пользователя (email, id)
            user_key_type = message_data.users["type"]
            queue_name = settings.rabbitmq_queue_manager
            if user_key_type == UserKeyType.EMAIL.value:
                for user_key in message_data.users["emails"]:
                    queue_data = await \
                        utils.fill_general_template_data(db,
                                                         template_id,
                                                         user_key_type,
                                                         user_key)
                    await producer.send(queue_name, queue_data)
            else:
                for user_key in message_data.users["ids"]:
                    queue_data = \
                        await utils.fill_general_template_data(db,
                                                               template_id,
                                                               user_key_type,
                                                               user_key)
                    await producer.send(queue_name, queue_data)

        elif action_type == ActionType.WEEKLY_FILMS.value:
            queue_name = settings.rabbitmq_queue_scheduler
            for rec in message_data.users:
                queue_data = await utils.fill_weekly_films_template_data(db,
                                                                         action_type,
                                                                         rec)
                await producer.send(queue_name, queue_data)

        return True


@lru_cache()
def get_notif_service() -> NotifService:
    return NotifService()
