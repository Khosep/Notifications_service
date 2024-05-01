from http import HTTPStatus
from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from db.postgres import get_session
from db.rabbitmq_producer import get_rabbitmq_producer
from rabbitmq import RabbitMQBroker
from schemas.schema import NewUserSchema, GeneralModel, WeeklyFilms
from services.notif_service import NotifService, get_notif_service

router = APIRouter()


@router.post("/registration", status_code=HTTPStatus.OK,
             description="Событие регистрации")
async def send_registration_message(message_data: NewUserSchema,
                                    notif_service: Annotated[
                                        NotifService, Depends(
                                            get_notif_service)],
                                    producer: Annotated[RabbitMQBroker, Depends(
                                        get_rabbitmq_producer)],
                                    db: AsyncSession = Depends(get_session)
                                    ):
    await notif_service.send_notification_to_broker(
        producer=producer,
        message_data=message_data,
        db=db,
        type='registration'
    )

    return HTTPStatus.OK


@router.post(
    "/manager",
    status_code=HTTPStatus.OK,
    description="Отправить полученные от менеджера данные для рассылки в очередь брокера",
)
async def send_to_manager_queue(
        message_data: GeneralModel,
        notif_service: Annotated[NotifService, Depends(get_notif_service)],
        producer: Annotated[RabbitMQBroker, Depends(get_rabbitmq_producer)],
        db: AsyncSession = Depends(get_session)
):
    """Отправляет сообщения группе пользователей."""

    await notif_service.send_notification_to_broker(
        producer=producer,
        message_data=message_data,
        db=db,
        type='manager'
    )

    return HTTPStatus.OK


@router.post(
    "/scheduler/weekly_films",
    status_code=HTTPStatus.OK,
    description="Отправить сообщения согласно cron задачам",
)
async def send_to_scheduler_queue(
        message_data: WeeklyFilms,
        notif_service: Annotated[NotifService, Depends(get_notif_service)],
        producer: Annotated[RabbitMQBroker, Depends(get_rabbitmq_producer)],
        db: AsyncSession = Depends(get_session)
):
    """Отправляет сообщения группе пользователей."""

    await notif_service.send_notification_to_broker(
        producer=producer,
        message_data=message_data,
        db=db,
        action_type='weekly_films'
    )

    return HTTPStatus.OK
