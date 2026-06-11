from fastapi import APIRouter, Depends

from api.dependencies.rabbitmq import get_rabbitmq_publisher
from api.schemas.browse import BrowseRequest
from api.services.browse import BrowseService
from api.services.rabbitmq import MessagePublisher

router = APIRouter()


@router.post("/browse")
async def browse(
    payload: BrowseRequest,
    publisher: MessagePublisher = Depends(get_rabbitmq_publisher),
):
    return await BrowseService(publisher=publisher).browse(str(payload.url))
