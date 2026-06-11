import asyncio
import json
from collections.abc import Callable, Awaitable

from aio_pika import connect_robust
from aio_pika.abc import (
    AbstractChannel,
    AbstractIncomingMessage,
    AbstractRobustConnection,
)
from loguru import logger

from consumer.core.config import settings

MessageHandler = Callable[[dict], Awaitable[None]]


class RabbitMQConsumer:
    def __init__(self, handler: MessageHandler):
        self.url = settings.rabbitmq_url
        self.queue_name = settings.rabbitmq_queue
        self.handler = handler
        self.connection: AbstractRobustConnection | None = None
        self.channel: AbstractChannel | None = None
        self._stop_event = asyncio.Event()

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

    async def _handle_message(self, message: AbstractIncomingMessage) -> None:
        async with message.process():
            payload = json.loads(message.body.decode())
            logger.debug("Received message: {}", payload)
            await self.handler(payload)

    async def consume(self) -> None:
        if not self.channel or self.channel.is_closed:
            raise RuntimeError("Consumer is not connected to RabbitMQ.")

        queue = await self.channel.get_queue(self.queue_name)
        await queue.consume(self._handle_message)
        logger.info("Consuming from queue '{}'...", self.queue_name)

        await self._stop_event.wait()

    def stop(self) -> None:
        logger.info("Stop signal received.")
        self._stop_event.set()

    async def close(self) -> None:
        if self.connection and not self.connection.is_closed:
            await self.connection.close()
            logger.info("RabbitMQ connection closed.")
