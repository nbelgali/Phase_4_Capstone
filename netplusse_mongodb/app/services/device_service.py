from app.events import create_offline_alert


class DeviceAlreadyExistsError(Exception):
    pass


class DeviceNotFoundError(Exception):
    pass


class DeviceService:
    def __init__(self, repository):
        self.repository = repository

    def register(self, device):
        payload = device.model_dump() if hasattr(device, "model_dump") else dict(device)
        if self.repository.get_device(payload["device_id"]):
            raise DeviceAlreadyExistsError(payload["device_id"])
        return self.repository.add_device(payload)

    def list(self):
        return self.repository.list_devices()

    def get(self, device_id):
        device = self.repository.get_device(device_id)
        if device is None:
            raise DeviceNotFoundError(device_id)
        return device

    def update_status(self, device_id, status_update):
        status = status_update.status if hasattr(status_update, "status") else status_update["status"]
        existing = self.repository.get_device(device_id)
        if existing is None:
            raise DeviceNotFoundError(device_id)

        previous_status = existing["status"]
        updated = self.repository.update_status(device_id, status)
        if previous_status == "online" and status == "offline":
            create_offline_alert(self.repository, device_id)
        return updated
