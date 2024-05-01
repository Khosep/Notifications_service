import os

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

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

    @property
    def rabbitmq_dsn(self) -> str:
        return f'amqp://{self.rabbitmq_user}:{self.rabbitmq_password}@{self.rabbitmq_host}:{self.rabbitmq_port}/'

    # Настройки Fastapi
    notif_fastapi_host: str = Field(default="127.0.0.1")
    notif_fastapi_port: int = Field(default=7555)
    # Настройки Swagger-документации
    project_name: str = "notif-service"
    version: str = "0.1.0"
    description: str = "Сервис уведомлений"
    openapi_docs_url: str = "/notif/openapi"
    openapi_url: str = "/notif/openapi.json"
    prefix: str = "/notif/v1"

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


settings = Settings()
