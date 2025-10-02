from pydantic import BaseModel
from datetime import datetime

class DeviceTelemetry(BaseModel):
    device_id: str
    timestamp: str
    lat: float
    long: float
    temperature: float
    humidity: float
    air_quality_index: int
    noise_level: int
