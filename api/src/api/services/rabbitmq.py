import json

from aio_pika import DeliveryMode, Message, connect_robust
from aio_pika.abc import AbstractChannel, AbstractRobustConnection

from api.core.config import settings


class RabbitMQPublisher:
    def __init__(self):
        self.url = settings.rabbitmq_url
        self.connection: AbstractRobustConnection | None = None
        self.channel: AbstractChannel | None = None

    async def connect(self):
        if not self.connection:
            self.connection = await connect_robust(self.url)
            self.channel = await self.connection.channel()

            await self.channel.declare_queue(
                "browse_queue",
                durable=True,
            )

    async def publish(self, message: dict):
        if not self.channel or self.channel.is_closed:
            raise RuntimeError("Producer is not connected to RabbitMQ.")

        await self.channel.default_exchange.publish(
            Message(
                body=json.dumps(message).encode(),
                delivery_mode=DeliveryMode.PERSISTENT,
            ),
            routing_key="browse_queue",
        )

    async def close(self):
        if self.channel and not self.channel.is_closed:
            await self.channel.close()
        if self.connection and not self.connection.is_closed:
            await self.connection.close()
