import asyncio
import signal

from loguru import logger

from consumer.services.rabbitmq import RabbitMQConsumer
from consumer.services.selenium_client import SeleniumClient

selenium = SeleniumClient()


async def handle_message(payload: dict) -> None:
    url = payload.get("url")
    if not url:
        logger.warning("Received message without 'url' field: {}", payload)
        return

    html = await selenium.fetch_html(url)
    logger.debug("HTML for {}:\n{}", url, html)


async def main() -> None:
    consumer = RabbitMQConsumer(handler=handle_message)

    loop = asyncio.get_running_loop()
    for sig in (signal.SIGINT, signal.SIGTERM):
        loop.add_signal_handler(sig, consumer.stop)

    await consumer.connect()
    logger.info("Consumer started, waiting for messages...")

    try:
        await consumer.consume()
    finally:
        await consumer.close()
        logger.info("Consumer stopped.")


if __name__ == "__main__":
    asyncio.run(main())
