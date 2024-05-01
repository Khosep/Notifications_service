from uuid import UUID

from pydantic import BaseModel


class NewUserSchema(BaseModel):
    user_id: str
    email: str
    password: str
    first_name: str
    last_name: str


class WeeklyFilms(BaseModel):
    users: list[dict]


class GeneralModel(BaseModel):
    template_id: int
    users: dict


class MessageData(BaseModel):
    users_ids: list[UUID]
    title: str
    # subject: str | None = None
    template_id: UUID


class EmailMessageData(MessageData):
    subject: str
