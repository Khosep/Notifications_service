from abc import ABC, abstractmethod
from email.message import EmailMessage

import aiosmtplib

from core.config import settings
from core.logger import logger
from core.schemas import SMTPData


class Sender(ABC):
    """Абстрактный класс-интерфейс для отправления сообщений."""

    @abstractmethod
    async def send(self, *args, **kwargs):
        """Отправляет сообщение клиенту."""
        raise NotImplementedError


class EmailSender(Sender):
    """Отправляет email клиенту."""

    def __init__(self, user_email: str, subject: str, content: str, smtp_data: SMTPData | None = None):
        self.user_email = user_email
        self.subject = subject
        self.content = content
        self.smtp_data = smtp_data or settings.smtp_data

        self.msg = EmailMessage()

    async def create_email_message(self) -> None:
        self.msg['From'] = self.smtp_data.sender
        self.msg['To'] = self.user_email
        self.msg['Subject'] = self.subject
        self.msg.add_alternative(self.content, subtype='html')

    async def send(self) -> None:
        try:
            await self.create_email_message()
            await aiosmtplib.send(
                self.msg,
                **self.smtp_data.model_dump(),
            )
            logger.info(f'Sent:\n{self.msg.as_string()}')
        except aiosmtplib.SMTPException as e:
            logger.error(f'Error: {e}')
            raise e
