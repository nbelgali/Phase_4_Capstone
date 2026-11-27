from copy import deepcopy


class InMemoryDeviceRepository:
    def __init__(self):
        self.devices = {}
        self.alerts = []

    def add_device(self, device):
        payload = self._as_dict(device)
        self.devices[payload["device_id"]] = deepcopy(payload)
        return deepcopy(self.devices[payload["device_id"]])

    def list_devices(self):
        return [deepcopy(device) for device in self.devices.values()]

    def get_device(self, device_id):
        device = self.devices.get(device_id)
        return deepcopy(device) if device is not None else None

    def update_status(self, device_id, status):
        if device_id not in self.devices:
            return None
        self.devices[device_id]["status"] = status
        return deepcopy(self.devices[device_id])

    def save_alert(self, alert):
        payload = self._as_dict(alert)
        self.alerts.append(deepcopy(payload))
        return deepcopy(payload)

    def list_alerts(self):
        return [deepcopy(alert) for alert in self.alerts]

    @staticmethod
    def _as_dict(value):
        if hasattr(value, "model_dump"):
            return value.model_dump()
        if hasattr(value, "dict"):
            return value.dict()
        return dict(value)
