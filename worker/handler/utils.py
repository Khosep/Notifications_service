import random

from jinja2 import Environment, select_autoescape
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import uuid4
from schemas.schema import NewUserSchema

env = Environment(
    autoescape=select_autoescape()
)


async def get_user_info(user_key_type: str, user_key: str):
    """Здесь должно быть получение информации о пользователе из БД.
        В рамках задачи остановимся на фейковых данных

        :param user_key_type: Тип поля, по которому будет отбираться
        пользователь (id, email)

        :param user_key: Идентификатор для поиска пользователя"""

    user_info = {
        "user_id": str(uuid4()),
        "email": "shark132@yandex.ru",
        "first_name": "Mike",
        "last_name": "Jordan"
    }

    return user_info


async def get_films_info(films: list[str]):
    """
    Здесь должно быть получение информации о фильмах из БД.

        В рамках задачи остановимся на фейковых данных

        :param films: список идентификаторов фильмов

        :param user_key: Идентификатор для поиска пользователя"""

    films = ["Iron man", "Thor", "Batman"]

    return "; ".join(films)


async def fill_registration_template_data(db: AsyncSession,
                                          user_info: NewUserSchema,
                                          reg_type_name: str = 'registration'):

    template = await db.execute(text(f"SELECT * from template_model where "
                                     f"action_type = '{reg_type_name}'"))
    template = template.first()
    content = template.content
    subject = template.subject
    template = env.from_string(content)
    template = template.render(user_info)

    result = {
        "user_id": user_info["user_id"],
        "template": template,
        "subject": subject,
        "email": user_info["email"]
    }

    return result


async def fill_general_template_data(db: AsyncSession, template_id: int,
                                     user_key_type, user_key):
    """Подготовка шаблона для общих уведомлений от менеджера."""

    user_info = await get_user_info(user_key_type, user_key)
    template = await db.execute(text(f"SELECT * from template_model where "
                                     f"id = '{template_id}'"))
    template = template.first()
    content = template.content
    subject = template.subject
    template = env.from_string(content)
    template = template.render(user_info)

    result = {
        "user_id": user_info["user_id"],
        "template": template,
        "subject": subject,
        "email": user_info["email"]
    }
    return result


async def fill_weekly_films_template_data(db: AsyncSession, action_type: str,
                                          user_films_info: dict):
    user_info = await get_user_info('id', user_films_info['user_id'])
    films = await get_films_info(user_films_info['films'])

    template = await db.execute(text(f"SELECT * from template_model where "
                                     f"action_type = '{action_type}'"))
    template = template.first()
    content = template.content
    subject = template.subject
    template = env.from_string(content)

    data = {**user_info, "films": films}

    template = template.render(data)

    result = {
        "user_id": user_info["user_id"],
        "template": template,
        "subject": subject,
        "email": user_info["email"]
    }

    return result
