from contextlib import asynccontextmanager

from fastapi import FastAPI

from api.services.rabbitmq import RabbitMQPublisher

from api.routes.browse import router as browse_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    publisher = RabbitMQPublisher()
    await publisher.connect()
    app.state.publisher = publisher
    try:
        yield
    finally:
        await publisher.close()


app = FastAPI(title="Avito Parser Service", lifespan=lifespan)

app.include_router(browse_router, prefix="/api")


@app.get("/health")
def health():
    return {"status": "ok"}
