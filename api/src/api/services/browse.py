from loguru import logger

from api.services.rabbitmq import MessagePublisher


class BrowseService:
    def __init__(self, publisher: MessagePublisher):
        self.publisher = publisher

    async def browse(self, url: str) -> dict:
        logger.info("Queuing browse request for URL: {}", url)
        await self.publisher.publish({"url": url})
        logger.debug("Message published successfully for URL: {}", url)
        return {"status": "queued", "url": url}
