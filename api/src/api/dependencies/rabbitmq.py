from fastapi import Request

from api.services.rabbitmq import RabbitMQPublisher


def get_rabbitmq_publisher(request: Request) -> RabbitMQPublisher:
    return request.app.state.publisher
