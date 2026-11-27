from pymongo import MongoClient

from app.config import MONGODB_DB_NAME, MONGODB_URI

_client = None


def get_mongo_client():
    global _client
    if _client is None:
        _client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
    return _client


def get_db():
    return get_mongo_client()[MONGODB_DB_NAME]


def close_mongo_client():
    global _client
    if _client is not None:
        _client.close()
        _client = None
