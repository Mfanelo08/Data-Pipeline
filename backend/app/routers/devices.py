"""API routes for device endpoints."""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional, List
from datetime import datetime
from app.db import get_db
from app.models import AdvancedEvent, HeartbeatEvent, HealthMonitorEvent, Device
from app.schemas import DeviceResponse, TimelineEvent, PaginatedResponse

router = APIRouter(prefix="/api/devices", tags=["devices"])


@router.get("", response_model=List[DeviceResponse])
def get_devices(
    db: Session = Depends(get_db)
):
    """Get all devices."""
    devices = db.query(Device).order_by(Device.last_seen.desc()).all()
    return [DeviceResponse.from_orm(device) for device in devices]


@router.get("/{device_id}", response_model=DeviceResponse)
def get_device(
    device_id: str,
    db: Session = Depends(get_db)
):
    """Get a specific device by ID."""
    device = db.query(Device).filter(Device.device == device_id).first()
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    return DeviceResponse.from_orm(device)


@router.get("/{device_id}/timeline", response_model=PaginatedResponse)
def get_device_timeline(
    device_id: str,
    from_time: Optional[datetime] = Query(None, alias="from", description="Start time (ISO format)"),
    to_time: Optional[datetime] = Query(None, alias="to", description="End time (ISO format)"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of results"),
    page: int = Query(1, ge=1, description="Page number"),
    db: Session = Depends(get_db)
):
    """
    Get combined timeline for a device across all event types.
    Returns events ordered by time_utc.
    """
    # Verify device exists
    device = db.query(Device).filter(Device.device == device_id).first()
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    
    # Build queries for each event type
    advanced_query = db.query(AdvancedEvent).filter(AdvancedEvent.device == device_id)
    heartbeat_query = db.query(HeartbeatEvent).filter(HeartbeatEvent.device == device_id)
    health_query = db.query(HealthMonitorEvent).filter(HealthMonitorEvent.device == device_id)
    
    # Apply time filters
    if from_time:
        advanced_query = advanced_query.filter(AdvancedEvent.time_utc >= from_time)
        heartbeat_query = heartbeat_query.filter(HeartbeatEvent.time_utc >= from_time)
        health_query = health_query.filter(HealthMonitorEvent.time_utc >= from_time)
    
    if to_time:
        advanced_query = advanced_query.filter(AdvancedEvent.time_utc <= to_time)
        heartbeat_query = heartbeat_query.filter(HeartbeatEvent.time_utc <= to_time)
        health_query = health_query.filter(HealthMonitorEvent.time_utc <= to_time)
    
    # Fetch all events
    advanced_events = advanced_query.all()
    heartbeat_events = heartbeat_query.all()
    health_events = health_query.all()
    
    # Combine and convert to timeline format
    timeline_events = []
    
    for event in advanced_events:
        data = {
            "lqi": event.lqi,
            "raw_data_hex": event.raw_data_hex,
            **event.decoded_json
        }
        timeline_events.append(TimelineEvent(
            id=event.id,
            event_type="advanced",
            device=event.device,
            seq_number=event.seq_number,
            time_unix=event.time_unix,
            time_utc=event.time_utc,
            data=data,
            created_at=event.created_at
        ))
    
    for event in heartbeat_events:
        data = {
            "battery_v": float(event.battery_v) if event.battery_v else None,
            "temperature": float(event.temperature) if event.temperature else None,
            **event.decoded_json
        }
        timeline_events.append(TimelineEvent(
            id=event.id,
            event_type="heartbeat",
            device=event.device,
            seq_number=event.seq_number,
            time_unix=event.time_unix,
            time_utc=event.time_utc,
            data=data,
            created_at=event.created_at
        ))
    
    for event in health_events:
        data = {
            "raw_data_hex": event.raw_data_hex,
            **event.decoded_json
        }
        timeline_events.append(TimelineEvent(
            id=event.id,
            event_type="uj",
            device=event.device,
            seq_number=event.seq_number,
            time_unix=event.time_unix,
            time_utc=event.time_utc,
            data=data,
            created_at=event.created_at
        ))
    
    # Sort by time_utc descending
    timeline_events.sort(key=lambda x: x.time_utc, reverse=True)
    
    # Apply pagination
    total = len(timeline_events)
    offset = (page - 1) * limit
    paginated_events = timeline_events[offset:offset + limit]
    
    return PaginatedResponse(
        items=[event.dict() for event in paginated_events],
        total=total,
        page=page,
        page_size=limit,
        has_next=(offset + limit) < total,
        has_prev=page > 1
    )

