from core.logger import logger
import aio_pika
import json

# TODO В РАЗРАБОТКЕ!
# docker compose -f docker-compose-worker.yml logs worker_notif

async def handler1(message_data: aio_pika.IncomingMessage):
    async with message_data.process():
        print(f'handler1:, {message_data.body=}')
        loaded_data = json.loads(message_data.body)
        print(f'\n{loaded_data=}\n')
        logger.info(f'handler1: {message_data=}')

async def handler2(message_data: aio_pika.IncomingMessage):
    async with message_data.process():
        print(f'handler2:, {message_data.body=}')
        loaded_data = json.loads(message_data.body)
        print(f'\n{loaded_data=}\n')
        logger.info(f'handler2: {message_data=}')

async def handler3(message_data: aio_pika.IncomingMessage):
    async with message_data.process():
        print(f'handler3:, {message_data.body=}')
        loaded_data = json.loads(message_data.body)
        print(f'\n{loaded_data=}\n')
        logger.info(f'handler3: {message_data=}')



