from fastapi import FastAPI

from .db import Base, engine
from . import models  # noqa: F401
from .router import router

app = FastAPI(title="WAS Server", version="1.0.0")
app.include_router(router)


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "was_server"}


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "WAS server is running"}
