from fastapi import APIRouter, HTTPException, status

from app.models import AlertResponse, DeviceCreate, DeviceResponse, StatusUpdate
from app.services.device_service import DeviceAlreadyExistsError, DeviceNotFoundError


router = APIRouter()


def configure_routes(service):
    @router.post("/devices", response_model=DeviceResponse, status_code=status.HTTP_201_CREATED,
                 responses={409: {"description": "Device ID already exists"}})
    def register_device(device: DeviceCreate):
        try:
            return service.register(device)
        except DeviceAlreadyExistsError as exc:
            raise HTTPException(status_code=409, detail=f"Device {exc.args[0]} already exists")

    @router.get("/devices", response_model=list[DeviceResponse])
    def list_devices():
        return service.list()

    @router.get("/devices/{device_id}", response_model=DeviceResponse,
                responses={404: {"description": "Device not found"}})
    def get_device(device_id: str):
        try:
            return service.get(device_id)
        except DeviceNotFoundError:
            raise HTTPException(status_code=404, detail=f"Device {device_id} not found")

    @router.patch("/devices/{device_id}/status", response_model=DeviceResponse,
                  responses={404: {"description": "Device not found"}})
    def update_device_status(device_id: str, update: StatusUpdate):
        try:
            return service.update_status(device_id, update)
        except DeviceNotFoundError:
            raise HTTPException(status_code=404, detail=f"Device {device_id} not found")

    @router.get("/alerts", response_model=list[AlertResponse])
    def list_alerts():
        return service.repository.list_alerts()

    @router.get("/health")
    def health():
        return {"status": "ok"}
