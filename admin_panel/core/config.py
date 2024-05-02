import os

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    API_NOTIFICATION_SERVICE_URL: str = Field(env='API_NOTIFICATION_SERVICE_URL')
    AUTH_SERVICE_URL: str = Field(env="AUTH_SERVICE_URL")
    SQLALCHEMY_DATABASE_URI: str = Field(env='SQLALCHEMY_DATABASE_URI')
    SECRET_KEY: str = Field('my_secret', env='SECRET_KEY')
    NOTIFICATION_TYPES: list = ['email', 'websocket', 'sms']
    ACTION_TYPES: list = ['general']
    STORAGE_PATH: str = Field('storage', env='STORAGE_PATH')
    SUPER_USER: str = Field(env='SUPER_USER')
    SUPER_PASSWORD: str = Field(env='SUPER_PASSWORD')


settings = Settings()
