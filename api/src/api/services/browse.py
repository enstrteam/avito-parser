from api.services.rabbitmq import RabbitMQPublisher


class BrowseService:
    def __init__(self, publisher: RabbitMQPublisher):
        self.publisher = publisher

    async def browse(self, url: str) -> dict:
        await self.publisher.publish({"url": url})
        return {"status": "queued", "url": url}
