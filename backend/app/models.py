"""SQLAlchemy models for database tables."""
from sqlalchemy import Column, String, Integer, BigInteger, Numeric, DateTime, Text
from sqlalchemy.dialects.postgresql import UUID, JSONB, TIMESTAMPTZ
from sqlalchemy.sql import func
import uuid
from app.db import Base


class AdvancedEvent(Base):
    """Model for Sigfox Advanced Data events."""
    __tablename__ = "sf_repeater_events_advanced"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    device = Column(Text, nullable=False, index=True)
    seq_number = Column(Integer, nullable=False)
    time_unix = Column(BigInteger, nullable=False)
    time_utc = Column(TIMESTAMPTZ, nullable=False, index=True)
    lqi = Column(Text)
    raw_data_hex = Column(Text)
    decoded_json = Column(JSONB, default={})
    created_at = Column(TIMESTAMPTZ, server_default=func.now())


class HeartbeatEvent(Base):
    """Model for Sigfox Heartbeat Data events."""
    __tablename__ = "sf_repeater_events_heartbeat"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    device = Column(Text, nullable=False, index=True)
    seq_number = Column(Integer, nullable=False)
    time_unix = Column(BigInteger, nullable=False)
    time_utc = Column(TIMESTAMPTZ, nullable=False, index=True)
    battery_v = Column(Numeric)
    temperature = Column(Numeric)
    decoded_json = Column(JSONB, default={})
    created_at = Column(TIMESTAMPTZ, server_default=func.now())


class HealthMonitorEvent(Base):
    """Model for UJ Health Monitor Data events."""
    __tablename__ = "sf_repeater_events_health_monitor"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    device = Column(Text, nullable=False, index=True)
    seq_number = Column(Integer, nullable=False)
    time_unix = Column(BigInteger, nullable=False)
    time_utc = Column(TIMESTAMPTZ, nullable=False, index=True)
    raw_data_hex = Column(Text)
    decoded_json = Column(JSONB, default={})
    created_at = Column(TIMESTAMPTZ, server_default=func.now())


class Device(Base):
    """Model for device tracking."""
    __tablename__ = "devices"

    device = Column(Text, primary_key=True)
    first_seen = Column(TIMESTAMPTZ, nullable=False)
    last_seen = Column(TIMESTAMPTZ, nullable=False)
    event_counts = Column(JSONB, default={"advanced": 0, "heartbeat": 0, "uj": 0})
    metadata = Column(JSONB, default={})

