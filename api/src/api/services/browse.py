from api.services.rabbitmq import MessagePublisher


class BrowseService:
    def __init__(self, publisher: MessagePublisher):
        self.publisher = publisher

    async def browse(self, url: str) -> dict:
        await self.publisher.publish({"url": url})
        return {"status": "queued", "url": url}
