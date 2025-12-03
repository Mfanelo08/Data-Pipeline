"""Pydantic schemas for API request/response validation."""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from uuid import UUID


class AdvancedEventBase(BaseModel):
    device: str
    seq_number: int
    time_unix: int
    time_utc: datetime
    lqi: Optional[str] = None
    raw_data_hex: Optional[str] = None
    decoded_json: Dict[str, Any] = {}


class AdvancedEventCreate(AdvancedEventBase):
    pass


class AdvancedEventResponse(AdvancedEventBase):
    id: UUID
    created_at: datetime

    class Config:
        from_attributes = True


class HeartbeatEventBase(BaseModel):
    device: str
    seq_number: int
    time_unix: int
    time_utc: datetime
    battery_v: Optional[float] = None
    temperature: Optional[float] = None
    decoded_json: Dict[str, Any] = {}


class HeartbeatEventCreate(HeartbeatEventBase):
    pass


class HeartbeatEventResponse(HeartbeatEventBase):
    id: UUID
    created_at: datetime

    class Config:
        from_attributes = True


class HealthMonitorEventBase(BaseModel):
    device: str
    seq_number: int
    time_unix: int
    time_utc: datetime
    raw_data_hex: Optional[str] = None
    decoded_json: Dict[str, Any] = {}


class HealthMonitorEventCreate(HealthMonitorEventBase):
    pass


class HealthMonitorEventResponse(HealthMonitorEventBase):
    id: UUID
    created_at: datetime

    class Config:
        from_attributes = True


class DeviceBase(BaseModel):
    device: str
    first_seen: datetime
    last_seen: datetime
    event_counts: Dict[str, int] = {"advanced": 0, "heartbeat": 0, "uj": 0}
    metadata: Dict[str, Any] = {}


class DeviceResponse(DeviceBase):
    class Config:
        from_attributes = True


class TimelineEvent(BaseModel):
    """Unified timeline event combining all event types."""
    id: UUID
    event_type: str  # 'advanced', 'heartbeat', or 'uj'
    device: str
    seq_number: int
    time_unix: int
    time_utc: datetime
    data: Dict[str, Any]  # Combined fields from the event
    created_at: datetime


class PaginatedResponse(BaseModel):
    """Generic paginated response wrapper."""
    items: List[Any]
    total: int
    page: int
    page_size: int
    has_next: bool
    has_prev: bool

