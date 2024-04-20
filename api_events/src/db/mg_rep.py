from motor.motor_asyncio import AsyncIOMotorClient
from config.config import settings

client = AsyncIOMotorClient(
    settings.mongo_host,
    int(settings.mongo_port),
    username=settings.mongo_username,
    password=settings.mongo_password,
    authSource=settings.mongo_db
)
db = client[settings.mongo_db]

template_collection = db.get_collection("templates")
