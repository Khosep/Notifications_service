from rabbitmq import RabbitMQBroker

producer: RabbitMQBroker | None = None


async def get_rabbitmq_producer() -> RabbitMQBroker:
    return producer
