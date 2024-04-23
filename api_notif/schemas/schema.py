from uuid import UUID

from pydantic import BaseModel


class MessageData(BaseModel):
    users_ids: list[UUID]
    title: str
    # subject: str | None = None
    template_id: UUID


class EmailMessageData(MessageData):
    subject: str
