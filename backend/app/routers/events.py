"""API routes for event endpoints."""
from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from typing import Optional, List
from datetime import datetime
from app.db import get_db
from app.models import AdvancedEvent, HeartbeatEvent, HealthMonitorEvent
from app.schemas import (
    AdvancedEventResponse,
    HeartbeatEventResponse,
    HealthMonitorEventResponse,
    PaginatedResponse
)

router = APIRouter(prefix="/api/events", tags=["events"])


def filter_decoded_json(decoded_json: dict, fields: Optional[List[str]] = None) -> dict:
    """Filter decoded_json to only include specified fields."""
    if fields is None or len(fields) == 0:
        return decoded_json
    
    filtered = {}
    for field in fields:
        if field in decoded_json:
            filtered[field] = decoded_json[field]
    return filtered


@router.get("/advanced", response_model=PaginatedResponse)
def get_advanced_events(
    device: Optional[str] = Query(None, description="Filter by device ID"),
    from_time: Optional[datetime] = Query(None, alias="from", description="Start time (ISO format)"),
    to_time: Optional[datetime] = Query(None, alias="to", description="End time (ISO format)"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of results"),
    page: int = Query(1, ge=1, description="Page number"),
    fields: Optional[List[str]] = Query(None, description="Fields to extract from decoded_json"),
    db: Session = Depends(get_db)
):
    """Get advanced events with filtering and pagination."""
    query = db.query(AdvancedEvent)
    
    # Apply filters
    if device:
        query = query.filter(AdvancedEvent.device == device)
    if from_time:
        query = query.filter(AdvancedEvent.time_utc >= from_time)
    if to_time:
        query = query.filter(AdvancedEvent.time_utc <= to_time)
    
    # Get total count
    total = query.count()
    
    # Apply pagination
    offset = (page - 1) * limit
    events = query.order_by(AdvancedEvent.time_utc.desc()).offset(offset).limit(limit).all()
    
    # Process events and filter decoded_json if needed
    items = []
    for event in events:
        event_dict = AdvancedEventResponse.from_orm(event).dict()
        if fields:
            event_dict["decoded_json"] = filter_decoded_json(event_dict["decoded_json"], fields)
        items.append(event_dict)
    
    return PaginatedResponse(
        items=items,
        total=total,
        page=page,
        page_size=limit,
        has_next=(offset + limit) < total,
        has_prev=page > 1
    )


@router.get("/heartbeat", response_model=PaginatedResponse)
def get_heartbeat_events(
    device: Optional[str] = Query(None, description="Filter by device ID"),
    from_time: Optional[datetime] = Query(None, alias="from", description="Start time (ISO format)"),
    to_time: Optional[datetime] = Query(None, alias="to", description="End time (ISO format)"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of results"),
    page: int = Query(1, ge=1, description="Page number"),
    fields: Optional[List[str]] = Query(None, description="Fields to extract from decoded_json"),
    db: Session = Depends(get_db)
):
    """Get heartbeat events with filtering and pagination."""
    query = db.query(HeartbeatEvent)
    
    # Apply filters
    if device:
        query = query.filter(HeartbeatEvent.device == device)
    if from_time:
        query = query.filter(HeartbeatEvent.time_utc >= from_time)
    if to_time:
        query = query.filter(HeartbeatEvent.time_utc <= to_time)
    
    # Get total count
    total = query.count()
    
    # Apply pagination
    offset = (page - 1) * limit
    events = query.order_by(HeartbeatEvent.time_utc.desc()).offset(offset).limit(limit).all()
    
    # Process events and filter decoded_json if needed
    items = []
    for event in events:
        event_dict = HeartbeatEventResponse.from_orm(event).dict()
        if fields:
            event_dict["decoded_json"] = filter_decoded_json(event_dict["decoded_json"], fields)
        items.append(event_dict)
    
    return PaginatedResponse(
        items=items,
        total=total,
        page=page,
        page_size=limit,
        has_next=(offset + limit) < total,
        has_prev=page > 1
    )


@router.get("/health_monitor", response_model=PaginatedResponse)
def get_health_monitor_events(
    device: Optional[str] = Query(None, description="Filter by device ID"),
    from_time: Optional[datetime] = Query(None, alias="from", description="Start time (ISO format)"),
    to_time: Optional[datetime] = Query(None, alias="to", description="End time (ISO format)"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of results"),
    page: int = Query(1, ge=1, description="Page number"),
    fields: Optional[List[str]] = Query(None, description="Fields to extract from decoded_json"),
    db: Session = Depends(get_db)
):
    """Get health monitor events with filtering and pagination."""
    query = db.query(HealthMonitorEvent)
    
    # Apply filters
    if device:
        query = query.filter(HealthMonitorEvent.device == device)
    if from_time:
        query = query.filter(HealthMonitorEvent.time_utc >= from_time)
    if to_time:
        query = query.filter(HealthMonitorEvent.time_utc <= to_time)
    
    # Get total count
    total = query.count()
    
    # Apply pagination
    offset = (page - 1) * limit
    events = query.order_by(HealthMonitorEvent.time_utc.desc()).offset(offset).limit(limit).all()
    
    # Process events and filter decoded_json if needed
    items = []
    for event in events:
        event_dict = HealthMonitorEventResponse.from_orm(event).dict()
        if fields:
            event_dict["decoded_json"] = filter_decoded_json(event_dict["decoded_json"], fields)
        items.append(event_dict)
    
    return PaginatedResponse(
        items=items,
        total=total,
        page=page,
        page_size=limit,
        has_next=(offset + limit) < total,
        has_prev=page > 1
    )

