from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import REPOSITORY_BACKEND
from app.db.collections import ensure_indexes
from app.db.mongo import close_mongo_client, get_db
from app.repositories.device_repository import InMemoryDeviceRepository
from app.repositories.mongo_device_repository import MongoDeviceRepository
from app.routes.devices import configure_routes, router
from app.services.device_service import DeviceService


@asynccontextmanager
async def lifespan(app: FastAPI):
    if REPOSITORY_BACKEND == "mongo":
        db = get_db()
        db.command("ping")
        ensure_indexes(db)
    yield
    close_mongo_client()


app = FastAPI(title="NetPulse Network Monitoring", lifespan=lifespan)

if REPOSITORY_BACKEND == "mongo":
    repository = MongoDeviceRepository()
else:
    repository = InMemoryDeviceRepository()

service = DeviceService(repository)
configure_routes(service)
app.include_router(router)
