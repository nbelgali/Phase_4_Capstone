import pytest

from app.models import DeviceCreate, StatusUpdate
from app.repositories.device_repository import InMemoryDeviceRepository
from app.services.device_service import (
    DeviceAlreadyExistsError,
    DeviceNotFoundError,
    DeviceService,
)


@pytest.fixture
def service():
    return DeviceService(InMemoryDeviceRepository())


def device(status="online"):
    return DeviceCreate(
        device_id="RTR-101",
        name="Branch Router",
        device_type="router",
        ip_address="192.168.10.1",
        status=status,
    )


def test_registration(service):
    result = service.register(device())
    assert result["device_id"] == "RTR-101"


def test_duplicate_registration(service):
    service.register(device())
    with pytest.raises(DeviceAlreadyExistsError):
        service.register(device())


def test_missing_device(service):
    with pytest.raises(DeviceNotFoundError):
        service.get("missing")


def test_initial_offline_registration_creates_no_alert(service):
    service.register(device(status="offline"))
    assert service.repository.list_alerts() == []


def test_online_to_offline_creates_one_alert(service):
    service.register(device(status="online"))
    service.update_status("RTR-101", StatusUpdate(status="offline"))
    assert len(service.repository.list_alerts()) == 1


def test_repeated_offline_creates_no_more_alerts(service):
    service.register(device(status="online"))
    service.update_status("RTR-101", StatusUpdate(status="offline"))
    service.update_status("RTR-101", StatusUpdate(status="offline"))
    assert len(service.repository.list_alerts()) == 1
