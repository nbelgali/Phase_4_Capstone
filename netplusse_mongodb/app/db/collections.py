from datetime import datetime

from app.config import ALERTS_COLLECTION, DEVICES_COLLECTION


def device_document(device):
    payload = dict(device)
    payload["location"] = payload.get("location")
    return payload


def alert_document(alert):
    payload = dict(alert)
    if isinstance(payload.get("timestamp"), datetime):
        return payload
    return payload


def device_from_document(document):
    if not document:
        return None
    payload = dict(document)
    payload.pop("_id", None)
    payload.setdefault("location", None)
    return payload


def alert_from_document(document):
    payload = dict(document)
    payload.pop("_id", None)
    return payload


def ensure_indexes(db):
    db[DEVICES_COLLECTION].create_index("device_id", unique=True, name="device_id_1")
    db[ALERTS_COLLECTION].create_index([("device_id", 1), ("timestamp", -1)], name="device_timestamp_1")
