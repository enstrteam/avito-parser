from fastapi import FastAPI

from api.routes.browse import router as browse_router

app = FastAPI(title="Avito Parser Service")

app.include_router(browse_router, prefix="/api")


@app.get("/health")
def health():
    return {"status": "ok"}
