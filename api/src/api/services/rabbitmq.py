import json
from typing import Protocol

from aio_pika import DeliveryMode, Message, connect_robust
from aio_pika.abc import AbstractChannel, AbstractRobustConnection
from loguru import logger

from api.core.config import settings


class MessagePublisher(Protocol):
    async def publish(self, message: dict) -> None: ...


class RabbitMQPublisher:
    def __init__(self):
        self.url = settings.rabbitmq_url
        self.queue_name = settings.rabbitmq_queue
        self.connection: AbstractRobustConnection | None = None
        self.channel: AbstractChannel | None = None

    async def connect(self):
        if self.connection and not self.connection.is_closed:
            return

        logger.info("Connecting to RabbitMQ at {}...", self.url)
        self.connection = await connect_robust(self.url)
        self.channel = await self.connection.channel()

        await self.channel.declare_queue(
            self.queue_name,
            durable=True,
        )
        logger.info("Connected. Queue '{}' declared.", self.queue_name)

    async def publish(self, message: dict) -> None:
        if not self.channel or self.channel.is_closed:
            raise RuntimeError("Producer is not connected to RabbitMQ.")

        await self.channel.default_exchange.publish(
            Message(
                body=json.dumps(message).encode(),
                delivery_mode=DeliveryMode.PERSISTENT,
            ),
            routing_key=self.queue_name,
        )
        logger.debug("Published message to '{}': {}", self.queue_name, message)

    async def close(self):
        if self.connection and not self.connection.is_closed:
            await self.connection.close()
            logger.info("RabbitMQ connection closed.")
