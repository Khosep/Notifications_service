from functools import lru_cache

from rabbitmq import RabbitMQBroker
from schemas.schema import EmailMessageData


class NotifService:
    """Класс для обработки поступающих данных и передачи в очередь сообщений."""

    async def send_notification_to_broker(
        self,
        producer: RabbitMQBroker,
        message_data: EmailMessageData,
    ):
        # TODO нужно 1)определить очередь 2)routing_key
        await producer.send(message_data.title, message_data.model_dump())
        return True


@lru_cache()
def get_notif_service() -> NotifService:
    return NotifService()
