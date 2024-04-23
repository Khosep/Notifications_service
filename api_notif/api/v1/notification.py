from http import HTTPStatus
from typing import Annotated

from fastapi import APIRouter, Depends

from db.rabbitmq_producer import get_rabbitmq_producer
from rabbitmq import RabbitMQBroker
from schemas.schema import EmailMessageData
from services.notif_service import NotifService, get_notif_service

router = APIRouter()


# TODO 1)Что на входе:
# разделить на разные endpoints в зависимости от того, менеджер ли, событие ли (event), генератор (scheduler) ли,
# т.к. будет разделение на разную входящую информацию

@router.post(
    "/manager",
    status_code=HTTPStatus.OK,
    description="Отправить полученные от менеджера данные для рассылки в очередь брокера",
)
async def send_to_manager_queue(
        message_data: EmailMessageData,
        notif_service: Annotated[NotifService, Depends(get_notif_service)],
        producer: Annotated[RabbitMQBroker, Depends(get_rabbitmq_producer)],
):
    """
    Отправляет сообщения группе пользователей
    """

    await notif_service.send_notification_to_broker(
        producer=producer,
        message_data=message_data,
    )

    return message_data
