from pymongo import ReturnDocument
from pymongo.errors import DuplicateKeyError

from app.config import ALERTS_COLLECTION, DEVICES_COLLECTION
from app.db.collections import alert_from_document, alert_document, device_document, device_from_document
from app.db.mongo import get_db
from app.services.device_service import DeviceAlreadyExistsError


class MongoDeviceRepository:
    def __init__(self, db=None):
        self.db = db or get_db()
        self.devices = self.db[DEVICES_COLLECTION]
        self.alerts = self.db[ALERTS_COLLECTION]

    def add_device(self, device):
        try:
            document = device_document(device)
            self.devices.insert_one(document)
            return device_from_document(document)
        except DuplicateKeyError as exc:
            raise DeviceAlreadyExistsError(document["device_id"]) from exc

    def list_devices(self):
        return [device_from_document(document) for document in self.devices.find({}, {"_id": 0})]

    def get_device(self, device_id):
        document = self.devices.find_one({"device_id": device_id}, {"_id": 0})
        return device_from_document(document)

    def update_status(self, device_id, status):
        result = self.devices.find_one_and_update(
            {"device_id": device_id},
            {"$set": {"status": status}},
            projection={"_id": 0},
            return_document=ReturnDocument.AFTER,
        )
        return device_from_document(result)

    def save_alert(self, alert):
        document = alert_document(alert)
        result = self.alerts.insert_one(document)
        document.pop("_id", None)
        return alert_from_document(document)

    def list_alerts(self):
        return [alert_from_document(document) for document in self.alerts.find({}, {"_id": 0}).sort("timestamp", 1)]
