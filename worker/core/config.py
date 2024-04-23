import os
from typing import Callable

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

from handler.handler import (handler1, handler2, handler3)

# Корень проекта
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
        return {
            self.rabbitmq_queue_manager: handler1,
            self.rabbitmq_queue_service: handler2,
            self.rabbitmq_queue_scheduler: handler3,
        }



settings = Settings()

