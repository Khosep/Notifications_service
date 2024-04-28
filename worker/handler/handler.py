import json
import pathlib
from typing import Any
from uuid import UUID

import aio_pika
from jinja2 import FileSystemLoader, Environment, Template

from core.logger import logger
from core.mock_data import users, templates, films
from core.schemas import UserData
from sender.sender import EmailSender

FILE_BASE_HTML_NAME = 'template_email.html'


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
        """
        Обрабатываем очередь 'scheduler': получаем данные, оформляем, отсылаем уведомления.
        """

        await _handler_process(message, 'scheduler')


async def _handler_process(message: aio_pika.IncomingMessage, queue_name: str) -> None:
    # Получаем данные из очереди
    message_data = json.loads(message.body)
    logger.info(f'{queue_name}: {message_data=}')

    # Получаем данные по пользователям, базовые данные по шаблону и др. дaнные
    fetcher = DataFetcher()
    template_data = fetcher.get_template_data(message_data['template_id'])
    users_data = fetcher.get_user_data(message_data['users_ids'])
    add_data = {}
    if queue_name == 'scheduler':
        films_list = fetcher.get_top_films()
        add_data['films'] = films_list
    logger.info(f'{template_data=}')
    logger.info(f'{users_data=}')

    template = TemplateBuilder(template_data).build_template()

    # Отправляем уведомление пользователям, предварительно наполнив данными
    for user_data in users_data:
        # "Добиваем" шаблон данными конкретного пользователя и дополнительными (если такие есть)
        content: str = template.render(**user_data.model_dump(), **add_data)
        logger.debug(f'{content=}')
        sender = EmailSender(
            user_email=user_data.user_email,
            subject=message_data['subject'],
            content=content,
        )
        await sender.send()


class DataFetcher:

    def get_user_data(self, users_ids: list[UUID]) -> list[UserData]:
        """Получаем данные по пользователям, в т.ч. их email."""

        users_data = [UserData(
            user_id=user_id,
            username=user['username'],
            user_email=user['email']
        ) for user_id, user in users.items() if user_id in users_ids]
        return users_data

    def get_template_data(self, template_id: UUID) -> dict[str, Any]:
        """Получаем данные для заполнения базового шаблона."""

        template_data = templates[template_id]
        return template_data

    def get_top_films(self, number: int | None = 5) -> list[str]:
        """Получаем данные по самым просматриваемым фильмам."""

        top_sorted_film_data = sorted(films.items(), key=lambda x: x[1]['views'], reverse=True)[:number]
        top_films = [film_data[1]['film'] for film_data in top_sorted_film_data]
        return top_films


class TemplateBuilder:
    """Формирование шаблона (добавление title и content)"""

    def __init__(self, template_data: dict[str, Any]):
        self.template_data = template_data

    def build_template(self) -> Template:
        """Формируем неперсонифицированный шаблон, наполняя основными данными."""

        html_template = self._get_html_template(FILE_BASE_HTML_NAME)
        base_template_str = html_template.render(**self.template_data)
        logger.debug(f'{base_template_str=}')
        base_template = Template(base_template_str)
        return base_template

    def _get_html_template(self, file_name: str) -> Template:
        """Получаем базовый html-шаблон."""

        current_path = pathlib.Path(__file__).resolve().parent
        loader = FileSystemLoader(current_path)
        env_ = Environment(loader=loader)
        return env_.get_template(file_name)
