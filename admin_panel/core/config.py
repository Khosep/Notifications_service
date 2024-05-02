import os

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    API_NOTIFICATION_SERVICE_URL: str = Field(env='API_NOTIFICATION_SERVICE_URL')
    AUTH_SERVICE_URL: str = Field(env="AUTH_SERVICE_URL")
    SQLALCHEMY_DATABASE_URI: str = os.getenv('SQLALCHEMY_DATABASE_URI')
    SECRET_KEY: str = Field('my_secret', env='SECRET_KEY')
    NOTIFICATION_TYPES: list = ['email', 'websocket', 'sms']
    ACTION_TYPES: list = ['general']
    STORAGE_PATH: str = os.getenv('STORAGE_PATH', 'storage')


settings = Settings()
