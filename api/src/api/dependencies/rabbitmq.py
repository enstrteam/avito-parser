from fastapi import Request

from api.services.rabbitmq import MessagePublisher


def get_rabbitmq_publisher(request: Request) -> MessagePublisher:
    return request.app.state.publisher
