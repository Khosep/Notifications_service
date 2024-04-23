import asyncio

from consumer.rabbitmq import RabbitMQBroker
from core.config import settings


async def main():
    consumer = RabbitMQBroker()
    connection = await consumer.connect()
    async with connection:
        # Декларирование очередей, binding, назначение обработчиков
        for queue_name, handler in settings.queue_handler_map.items():
            queue = await consumer.declare_queue(queue_name)
            await consumer.bind(queue)
            await consumer.read(queue_name, handler)
        await asyncio.Future()



if __name__ == '__main__':
    asyncio.run(main())
