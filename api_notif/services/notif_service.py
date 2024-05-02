from functools import lru_cache
from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession

from core.config import settings
from rabbitmq import RabbitMQBroker
from services import utils
from services.enums import ActionType


class NotifService:
    """Класс для обработки поступающих данных и передачи в очередь сообщений."""

    async def send_notification_to_broker(
            self,
            producer: RabbitMQBroker,
            message_data: Any,
            action_type: str
    ):
        if action_type == ActionType.REGISTRATION.value:
            queue_name = settings.rabbitmq_queue_service
        elif action_type == ActionType.MANAGER.value:
            queue_name = settings.rabbitmq_queue_manager
        else:
            queue_name = settings.rabbitmq_queue_scheduler

        message_data = message_data.model_dump()
        message_data["action_type"] = action_type

        await producer.send(queue_name, message_data)

        return True


@lru_cache()
def get_notif_service() -> NotifService:
    return NotifService()
