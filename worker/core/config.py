import os
from typing import Callable

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

from core.schemas import SMTPData

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_PATH = os.path.join(os.path.dirname(BASE_DIR), ".env")


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ENV_PATH, env_file_encoding="utf-8", extra="ignore"
    )
    # Настройки RabbitMQ dsn
    rabbitmq_user: str = Field(default='guest')
    rabbitmq_password: str = Field(default='guest')
    rabbitmq_host: str = Field(default='localhost')
    rabbitmq_port: int = Field(default='5672')

    admin_p_postgres_user: str = Field('postgres', env='POSTGRES_USER')
    admin_p_postgres_password: str = Field('postgres', env='POSTGRES_PASSWORD')
    admin_p_postgres_host: str = Field('localhost', env='POSTGRES_HOST')
    admin_p_postgres_port: str = Field('5432', env='POSTGRES_PORT')
    admin_p_postgres_db: str = Field('notification_templates',
                                     env='POSTGRES_DB')
    admin_p_postgres_db_echo: bool = Field(False, env='POSTGRES_DB_ECHO')

    notify_postgres_user: str = Field('postgres', env='POSTGRES_NOTIFY_USER')
    notify_postgres_password: str = Field('postgres',
                                          env='POSTGRES_NOTIFY_PASSWORD')
    notify_postgres_host: str = Field('localhost', env='POSTGRES_NOTIFY_HOST')
    notify_postgres_port: str = Field('5432', env='POSTGRES_NOTIFY_PORT')
    notify_postgres_db: str = Field('notification_templates',
                                     env='POSTGRES_NOTIFY_DB')
    notify_postgres_db_echo: bool = Field(False, env='POSTGRES_NOTIFY_DB_ECHO')

    @property
    def rabbitmq_dsn(self) -> str:
        return f'amqp://{self.rabbitmq_user}:{self.rabbitmq_password}@{self.rabbitmq_host}:{self.rabbitmq_port}'

    # Настройки очереди
    rabbitmq_exchange_name: str = 'email'
    rabbitmq_queue_manager: str = Field(default='manager')
    rabbitmq_queue_service: str = Field(default='service')
    rabbitmq_queue_scheduler: str = Field(default='scheduler')

    @property
    def rabbitmq_queues(self) -> list[str]:
        return [
            self.rabbitmq_queue_manager,
            self.rabbitmq_queue_service,
            self.rabbitmq_queue_scheduler,
        ]

    @property
    def queue_handler_map(self) -> dict[str, Callable]:
        from handler.handler import (handler1, handler2, handler3)
        return {
            self.rabbitmq_queue_manager: handler1,
            self.rabbitmq_queue_service: handler2,
            self.rabbitmq_queue_scheduler: handler3,
        }

    # Настройки SMTP (Yandex)
    smtp_server: str = 'smtp.yandex.ru'
    smtp_port: int = 465
    smtp_login: str = 'your_login'
    smtp_password: str = 'your_password'
    smtp_email: str = 'your_login@yandex.ru'
    smtp_use_tls: bool = True

    # "is_real_sending=False - (ретранслирует сообщение в консоль)"
    # команда для запуска локального почтового сервера:
    # sudo python -m smtpd -n -c DebuggingServer localhost:25
    is_real_sending: bool = True

    @property
    def smtp_data(self) -> SMTPData:
        if not self.is_real_sending:
            return SMTPData(sender=self.smtp_email)

        return SMTPData(
            sender=self.smtp_email,
            hostname=self.smtp_server,
            port=self.smtp_port,
            username=self.smtp_login,
            password=self.smtp_password,
            use_tls=self.smtp_use_tls,
        )


settings = Settings()
