import os

from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings

load_dotenv('../.env')


class Settings(BaseSettings):
    mongo_db: str = os.getenv('MONGO_DB')
    mongo_username: str = os.getenv('MONGO_USERNAME')
    mongo_password: str = os.getenv('MONGO_PASSWORD')
    mongo_host: str = os.getenv('MONGO_HOST')
    mongo_port: int = os.getenv('MONGO_PORT')
    # authjwt_secret_key: str = Field('most-secret_token', env='JWT_SECRET_KEY')
    # access_expires: int = Field(1500, env='JWT_ACCESS_EXPIRE_TIME_IN_MINUTES')
    celery_broker_url: str = os.getenv('CELERY_BROKER_URL')
    celery_result_backend: str = os.getenv('CELERY_RESULT_BACKEND')


settings = Settings()
