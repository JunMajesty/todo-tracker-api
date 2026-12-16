from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.api import items, ping
from app.db import database, engine, metadata

@asynccontextmanager
async def lifespan(app: FastAPI):
    metadata.create_all(engine)
    await database.connect()
    yield
    await database.disconnect()

app = FastAPI(title="Fork API", lifespan=lifespan)
app.include_router(ping.router)
app.include_router(items.router, prefix="/api", tags=["items"])
