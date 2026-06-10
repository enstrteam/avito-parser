from fastapi import APIRouter

from api.schemas.browse import BrowseRequest

router = APIRouter()


@router.post("/browse")
async def browse(payload: BrowseRequest):
    return {"status": "queued", "url": str(payload.url)}
