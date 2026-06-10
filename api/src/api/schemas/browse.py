from pydantic import BaseModel, HttpUrl


class BrowseRequest(BaseModel):
    url: HttpUrl
