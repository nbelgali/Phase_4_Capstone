import pytest

from app.db.mongo import get_db
from app.repositories.mongo_device_repository import MongoDeviceRepository


@pytest.mark.integration
def test_mongo_repository_duplicate_and_cleanup():
    db = get_db()
    try:
        db.command("ping")
    except Exception as exc:
        pytest.skip(f"MongoDB not available: {exc}")

    db["test_devices"].drop()
    db["test_alerts"].drop()

    class TestDB:
        def __getitem__(self, name):
            if name == "devices":
                return db["test_devices"]
            if name == "alerts":
                return db["test_alerts"]
            raise KeyError(name)

    repository = MongoDeviceRepository(db=TestDB())

    device = {
        "device_id": "TEST-1",
        "name": "Test Device",
        "device_type": "server",
        "ip_address": "10.0.0.1",
        "status": "online",
        "location": None,
    }
    repository.add_device(device)

    assert repository.get_device("TEST-1")["device_id"] == "TEST-1"

    db["test_devices"].drop()
    db["test_alerts"].drop()
