from uuid import UUID

from pydantic import BaseModel


class SMTPData(BaseModel):
    sender: str
    hostname: str | None = 'localhost'
    port: int | None = 25
    username: str | None = None
    password: str | None = None
    use_tls: bool | None = False


class UserData(BaseModel):
    user_id: UUID
    username: str
    user_email: str
