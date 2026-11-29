from fastapi import FastAPI

from app.routers.post import router as post_router

app = FastAPI(title="Personal Blog")
app.include_router(post_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
